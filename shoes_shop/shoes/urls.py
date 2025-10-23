from django.urls import path
from shoes import views


app_name = "shoes"


urlpatterns = [
    path("", views.home, name="home"),
    path("nike/", views.nike, name="nike")
]