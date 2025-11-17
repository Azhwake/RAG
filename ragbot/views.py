from django.shortcuts import render

def home(request):
    return render(request, 'ragbot/home.html')

def about(request):
    return render(request, 'ragbot/about.html')
