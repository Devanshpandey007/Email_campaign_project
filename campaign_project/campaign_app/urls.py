

from django.urls import path
from .views import *

urlpatterns = [
    path('subscribers/', ManageSubscribers.as_view(), name='subscriber-list-create'),
    path('', subscribers_screen, name='subscribers-screen'),
    path('send-mail/', send_email_to_all.as_view(), name='send-email'),
    path('send-mail-screen/', mailTemplate_screen, name="send-mail-screen"),
    path('subscribers/<int:pk>/', ManageSubscribers.as_view()),
]