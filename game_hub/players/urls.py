from django.urls import path
from players import views


app_name = "players"


urlpatterns = [
    path("players/", views.all_players, name = "players"),
    path("current_time/", views.all_players, name = "date")
]
