# lotus_mind/urls.py
from django.urls import path
from . import views

app_name = 'lotus_mind'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
]