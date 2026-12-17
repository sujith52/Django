from django.urls import path, include
from . import views

urlpatterns = [
    path('home/', views.home, name='main_page'),
    path('about/', views.about, name='about_page'),
    path('time/', views.curr_time, name='current time'),
    path('greet_user/<str:name>', views.greet_user , name='greeting user name')
]