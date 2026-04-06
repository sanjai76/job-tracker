from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from .models import JobApplication

def dashboard(request):
    jobs = JobApplication.objects.all()
    return render(request, 'dashboard.html', {'jobs': jobs})