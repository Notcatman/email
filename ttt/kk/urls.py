from django.urls import path
from .views import EmailCreateView

urlpatterns = [
    path('sendemail/', EmailCreateView.as_view(), name='send------email'),
]