from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Ashwaq! Django is running ")
