from django.urls import path, include
from . import views

urlpatterns = [
    path('home/', views.home, name='main_page'),
    path('about/', views.about, name='about_page'),
]