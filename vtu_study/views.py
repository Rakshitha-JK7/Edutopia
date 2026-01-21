from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    if request.user.is_authenticated:
        return render(request, 'dashboard.html')
    return render(request, 'landing.html')

@login_required
def subject_detail(request):
    return render(request, 'dashboard.html')
