from django.contrib import admin
from .models import QRToken, AttendanceLog

@admin.register(QRToken)
class QRTokenAdmin(admin.ModelAdmin):
    list_display = ("token", "user", "created_at", "valid_until", "qr_image")
    readonly_fields = ("token", "created_at")

@admin.register(AttendanceLog)
class AttendanceLogAdmin(admin.ModelAdmin):
    list_display = ("user", "token", "timestamp", "status")
