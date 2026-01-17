from django.shortcuts import render

def home(request):
    return render(request, 'dashboard.html')

def subject_detail(request):
    return render(request, 'dashboard.html')
