from django.shortcuts import render
# from rest_framework.views import APIView
# from rest_framework.response import Response
from django.core.mail import send_mail
from .serializers import EmailSerializer
from .models import Emaillllllllllllllllllsslslslslslslslslsllslslslslslsll
from rest_framework import generics

class EmailCreateView(generics.CreateAPIView):
    queryset = Emaillllllllllllllllllsslslslslslslslslsllslslslslslsll.objects.all()
    serializer_class = EmailSerializer

    def perform_create(self, serializer):
        
        instance = serializer.save()
    
        send_mail(
            subject=instance.subject,
            message=instance.message,
            from_email=instance.sender_email,
            recipient_list=[instance.recipiend_email],
            fail_silently=False,
        )