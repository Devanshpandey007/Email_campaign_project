import os
from celery import Celery
from celery.schedules import crontab
import django
import concurrent.futures

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campaign_project.settings')
django.setup()

from django.utils import timezone
from django.template.loader import render_to_string
from .models import Campaign, Subscriber
from .emailConfig.mailgunConfig import send_campaign_message

app = Celery('campaign_project')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

@app.task
def send_scheduled_campaign(campaign_id):
    try:
        campaign = Campaign.objects.get(id=campaign_id)
        if campaign.published_date > timezone.now():
            return "Not time to send"
        context = {
            'subject': campaign.subject,
            'preview_text': campaign.preview_text,
            'article_url': campaign.article_url,
            'plain_text_content': campaign.plain_text_content,
            'html_content': campaign.html_content,
            'published_date': campaign.published_date,
        }
        final_html_content = render_to_string('baseTemplate.html', context)
        subscribers = Subscriber.objects.filter(is_active=True)

        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [
                executor.submit(
                    send_campaign_message,
                    subscriber.email,
                    campaign.subject,
                    final_html_content,
                    campaign.plain_text_content
                )
                for subscriber in subscribers
            ]

            for future in concurrent.futures.as_completed(futures):
                try:
                    result = future.result()
                except Exception as exc:
                    print(f"Email sending generated an exception: {exc}")
        return "Emails sent"
    except Campaign.DoesNotExist:
        return "Campaign not found"

@app.task
def check_and_send_due_campaigns():
    now = timezone.now()
    due_campaigns = Campaign.objects.filter(published_date__lte=now)
    for campaign in due_campaigns:
        send_scheduled_campaign.delay(campaign.id)

@app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(
        crontab(minute='*'),
        check_and_send_due_campaigns.s(),
        name='Send scheduled campaigns every minute'
    )