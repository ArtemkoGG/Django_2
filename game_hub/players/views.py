from django.shortcuts import render
from django.http import HttpResponse
import datetime


def all_players(request):
    player_list = ["S1mple", "Monesy"]
    return HttpResponse(f"This our users: {player_list[0]}, {player_list[1]}")


def current_time(request):
    date = datetime.datetime.now()
    return HttpResponse(date)
