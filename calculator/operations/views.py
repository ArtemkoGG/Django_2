from django.shortcuts import render
from django.http import HttpResponse


def calculator(request ,num1, operation, num2):
    num1 = int(num1)
    num2 = int(num2)
    operation = input("Вкажіть операцію: Додавання - plus, Віднімання - minus, Множення - multiply, Ділення - divide")

    if operation == plus:
        my_num = num1 + num2
        return HttpResponse(f"{num1} + {num2} = {my_num}")


    if operation == minus:
        my_num = num1 - num2
        return HttpResponse(f"{num1} - {num2} = {my_num}")


    if operation == multiply:
        my_num = num1 * num2
        return HttpResponse(f"{num1} * {num2} = {my_num}")


    if operation == divide:
        my_num = num1 / num2
        return HttpResponse(f"{num1} / {num2} = {my_num}")