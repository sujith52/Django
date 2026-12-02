from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View

def log_view(func):
    def wrapper(request, *args, **kwargs):
        print(f"Request : {request.path}")
        return func(request, *args, *kwargs)
    return wrapper

@method_decorator(log_view, name="dispatch")
class HelloView(View):
    def get(self, request):
        return JsonResponse({"message": "Hello"})