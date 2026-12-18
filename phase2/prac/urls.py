from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name="home" ),
    path('dash/', views.dash, name="dashboard" ),
    path('nav/', views.nav, name="navbar" ),
    path('footer/', views.footer, name="footer" ),
    path('novels/', views.novels, name="novels" ),
    path('port/', views.port, name="portifolio" ),
    path('cook/', views.cook, name="cook" ),
]

