from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def home_view(request):
    return render(request, "myapp/home.html")


def some(request):
    return render(request, "myapp/some.html")