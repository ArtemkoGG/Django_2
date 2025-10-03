from django.shortcuts import render
from django.http import HttpResponse


def our_games(request):
    game_list = ["Cs2", "Dota 2"]
    return HttpResponse(f"Our games: {game_list[0]}, {game_list[1]}")


def my_fav_game(request):
    cs_2 = "My favorite game"
    return HttpResponse("Cs2", cs_2)


def game_news(request):
    news = ["The biggest sale on Games today only!"]
    return HttpResponse(news)