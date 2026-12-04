
from django.contrib import admin
from django.urls import path, include
from .views import HelloView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', HelloView.as_view(), name="greet"),
    path("",include("contacts.urls")),
]
