from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, django! This is the index view of the pro app.")
