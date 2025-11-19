from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def mood_tracker(request):
    return render(request, 'mood_tracker.html')

@login_required
def mood_history(request):
    # You'll implement this later
    return render(request, 'mood_history.html')