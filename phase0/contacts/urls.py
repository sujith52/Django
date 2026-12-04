from django.urls import path
from . import views

urlpatterns = [
    path("", views.contact_list, name="contact_list"),
    path("delete/<int:pk>/", views.delete_contact, name="delete_contact"),
    path("save-json/", views.save_to_json, name="save_to_json"),
]