from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='blog-home-page'),
    path('about/', views.about, name='blog-about'),
    path('5views/', views.five_views, name='5_views'),
    path('json/', views.json_string, name='json_strings'),
    path('name/<str:na>/', views.name, name='name'),
    path('number/<int:num>/', views.number, name='number'),
]