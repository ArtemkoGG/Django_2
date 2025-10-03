from django.shortcuts import render
from django.http import HttpResponse


def weather(request):
    context = {
        'city': 'Київ',
        'temperature': 18,
        'humidity': 65,
        'conditions': ['Сонячно', 'Вітряно'],
        'forecast': [
            {'day': 'Завтра', 'temp': 20},
            {'day': 'Післязавтра', 'temp': 15},
            {'day': 'Четвер', 'temp': 22}
        ]
    }

    return render(request, "city/home.html", context)
