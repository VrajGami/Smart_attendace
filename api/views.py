from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from attendance.models import QRToken, AttendanceLog
from .serializers import QRTokenSerializer, AttendanceLogSerializer

class GenerateQRForUserView(APIView):
    def post(self, request):
        user_id = request.data.get("user_id")
        if not user_id:
            return Response({"error": "user_id required"}, status=status.HTTP_400_BAD_REQUEST)
        # TODO: create QRToken and QR image logic here
        return Response({"message": "QR token generated"})

class VerifyQRView(APIView):
    def post(self, request):
        token_str = request.data.get("token")
        if not token_str:
            return Response({"error": "token required"}, status=status.HTTP_400_BAD_REQUEST)
        # TODO: validate token and create AttendanceLog
        return Response({"message": "QR verified"})
