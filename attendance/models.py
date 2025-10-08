import uuid
from django.conf import settings
from django.db import models

def make_token():
    return uuid.uuid4().hex

class QRToken(models.Model):
    token = models.CharField(max_length=64, default=make_token, unique=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="qr_tokens")
    created_at = models.DateTimeField(auto_now_add=True)
    valid_until = models.DateTimeField(null=True, blank=True)
    qr_image = models.ImageField(upload_to="qrcodes/", null=True, blank=True)

class AttendanceLog(models.Model):
    STATUS_CHOICES = [("SUCCESS","Success"), ("FAILED","Failed"), ("PENDING","Pending")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    token = models.CharField(max_length=64, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="PENDING")
    captured_image = models.ImageField(upload_to="captures/", null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
