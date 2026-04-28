from django.db import models

class Emaillllllllllllllllllsslslslslslslslslsllslslslslslsll(models.Model):
    subject = models.CharField(max_length=50)
    message = models.TextField(blank=True, null=True)
    sender_email = models.EmailField(null=False, default='')
    recipiend_email = models.EmailField(null=False, default='')

    def __str__(self):
        return self.subject