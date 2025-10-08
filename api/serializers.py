from rest_framework import serializers
from attendance.models import QRToken, AttendanceLog

class QRTokenSerializer(serializers.ModelSerializer):
    class Meta:
        model = QRToken
        fields = ["id","token","user","created_at","valid_until","qr_image"]

class AttendanceLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceLog
        fields = ["id","user","token","timestamp","status","captured_image","notes"]
