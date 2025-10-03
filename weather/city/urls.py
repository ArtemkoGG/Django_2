from django.urls import path
from city import views


app_name = "city"

urlpatterns = [
    path("", views.weather, name = "home")
]