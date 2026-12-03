
import json
from pathlib import Path
from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect
from .models import Contact

# Create your views here.

def contact_list(request):
    if request.method == "POST":
        name = request.POST.get("name","").strip()
        ph