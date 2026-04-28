from rest_framework import serializers
from .models import *

class EmailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Emaillllllllllllllllllsslslslslslslslslsllslslslslslsll
        fields = ['subject', 'message', 'sender_email', 'recipiend_email']