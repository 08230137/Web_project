from django.urls import path
from . import views

app_name = 'mood_tracker'

urlpatterns = [
    path('', views.mood_tracker, name='mood_tracker'),
    path('history/', views.mood_history, name='mood_history'),
]