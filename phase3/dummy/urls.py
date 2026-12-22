
from django.urls import path, include
from . import views
urlpatterns = [
    path("movies/", views.movie_list, name="movie_list"),
    path('hi/', views.post_list, name="post_list"),
    path("<slug:slug>/", views.post_details, name="post_details"),
    
]
