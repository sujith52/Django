from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.utils import timezone

# Create your views here.

def home(req):
    return render(req,'excer/home.html')

def about(req):
    return render(req, 'excer/about.html')

def curr_time(req):
    '''Returning the current time zone into iso format bros !'''
    if req.method != "GET":
        return JsonResponse({"error" : "method is not allowed !"}, status=405)
    now = timezone.now()
    return JsonResponse(
        {
            "iso": now.isoformat(),
            "timestamp": int(now.timestamp()),
            "timezone" : str(timezone.get_current_timezone()),
        }
    )

def greet_user(req, name:str):
    '''User name !'''
    if req.method != "GET":
        return JsonResponse({"error": "this method was not allowed !"}, status=405)
    clean_name = name.strip()
    if not clean_name:
        return JsonResponse({"error": "name cannot be empty"}, status=404)
    return JsonResponse(
        {
            "greeting" : f"Hello bro {clean_name} !",
            "name": f"{clean_name}"
        }
    )