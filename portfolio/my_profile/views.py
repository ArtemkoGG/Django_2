from django.shortcuts import render
from django.http import HttpResponse


def profile(request):
    return render(request, "my_profile/home.html")


def about(request):
    return render(request, "my_profile/about.html")


def projects(request):
    return render(request, "my_profile/projects.html")


def services(request):
    return render(request, "my_profile/services.html")


def premium_service(request):
    return render(request, "my_profile/premium.html")


def base_service(request):
    return render(request, "my_profile/base.html")


def standard_service(request):
    return render(request, "my_profile/standard.html")


def articles(request):
    return render(request, "my_profile/articles.html")

