from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
import concurrent.futures

from rest_framework.views import APIView
from .serializers import *
from rest_framework.response import Response
from rest_framework import status
from .models import *

from .emailConfig.mailgunConfig import send_campaign_message



@method_decorator(csrf_exempt, name='dispatch')
class ManageSubscribers(APIView):
    def get(self, request):
        subsList = Subscriber.objects.all()
        serializer = SubscriberSerializer(subsList, many=True)
        return Response(serializer.data)
        
    def post(self, request):
        try:
            serializer = SubscriberSerializer(data=request.data)
            
            if serializer.is_valid():
                print("Valid data received:", serializer.validated_data)
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    def patch(self, request, pk):
        try:

            submodel = get_object_or_404(Subscriber, pk=pk)
            serializer = SubscriberSerializer(submodel, data=request.data, partial=True)
            
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

def subscribers_screen(request):
    return render(request, 'subscribersScreen.html')

def mailTemplate_screen(request):
    return render(request, 'mailTemplate.html')



class send_email_to_all(APIView):
    def post(self, request):
        try:
            campaign_serializer = CampaignSerializer(data=request.data)
            if not campaign_serializer.is_valid():
                return Response(
                    {"errors": campaign_serializer.errors},
                    status=status.HTTP_400_BAD_REQUEST
                )
            campaign_serializer.save()
            return Response(
                {"message": "Campaign scheduled successfully.", "campaign": campaign_serializer.data},
                status=status.HTTP_201_CREATED
            )
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )



# class send_email_to_all(APIView):
#     def post(self, request):
#         try:
#             context = {
#                 'subject': request.data.get('subject'),
#                 'preview_text': request.data.get('preview_text'),
#                 'article_url': request.data.get('article_url'),
#                 'plain_text_content': request.data.get('plain_text_content'),
#                 'html_content': request.data.get('html_content'),
#                 'published_date': request.data.get('published_date'),
#             }

#             # Validate and save the campaign
#             campaign_serializer = CampaignSerializer(data=request.data)
#             if not campaign_serializer.is_valid():
#                 return Response(
#                     {"errors": campaign_serializer.errors},
#                     status=status.HTTP_400_BAD_REQUEST
#                 )
#             campaign = campaign_serializer.save()

#             # Render the email content
#             final_html_content = render_to_string('baseTemplate.html', context)

#             # Send emails to all active subscribers using ThreadPoolExecutor
#             subscribers = Subscriber.objects.filter(is_active=True)
#             with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
#                 futures = [
#                     executor.submit(
#                         send_campaign_message,
#                         subscriber.email,
#                         context['subject'],
#                         final_html_content,
#                         context['plain_text_content']
#                     )
#                     for subscriber in subscribers
#                 ]
#                 # Optionally, wait for all to complete and check results
#                 for future in concurrent.futures.as_completed(futures):
#                     try:
#                         result = future.result()
#                         # You can log result here if needed
#                     except Exception as exc:
#                         print(f"Email sending generated an exception: {exc}")

#             print("All emails dispatched successfully!")
#             return Response(
#                 {"message": "Campaign created and emails sent.", "campaign": campaign_serializer.data},
#                 status=status.HTTP_201_CREATED
#             )
#         except Exception as e:
#             return Response(
#                 {"error": str(e)},
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )





   




