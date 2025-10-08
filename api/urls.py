from django.urls import path
from .views import GenerateQRForUserView, VerifyQRView

urlpatterns = [
    path("generate-qr/", GenerateQRForUserView.as_view(), name="generate-qr"),
    path("verify-qr/", VerifyQRView.as_view(), name="verify-qr"),
]
