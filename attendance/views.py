from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .models import QRToken, AttendanceLog

@csrf_exempt
def verify_qr(request):
    if request.method == "POST":
        data = json.loads(request.body)
        token_str = data.get("token")
        try:
            token = QRToken.objects.get(token=token_str)
        except QRToken.DoesNotExist:
            return JsonResponse({"status": "FAILED", "error": "Invalid token"})

        log = AttendanceLog.objects.create(user=token.user, token=token_str, status="SUCCESS")
        return JsonResponse({
            "status": "SUCCESS",
            "user": token.user.username,
            "timestamp": log.timestamp
        })
    return JsonResponse({"status": "FAILED", "error": "Invalid request"})
