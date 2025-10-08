from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def scanner(request):
    return render(request, "frontend/scanner.html")
