from django.urls import path
from games import views


app_name = "games"


urlpatterns = [
    path("games/", views.our_games, name = "games"),
    path("my_fav_game/", views.my_fav_game, name = "my_fav_game"),
    path("game_news/", views.game_news, name = "game_news")
]