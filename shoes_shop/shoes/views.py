from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, "shoes/home.html")


def nike(request):
    return render(request, "shoes/nike.html")


