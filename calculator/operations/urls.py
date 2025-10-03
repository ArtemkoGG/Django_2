from django.urls import path
from operations import views


app_name = "operations"


urlpatterns = [
    path("calculator/<int:num1>/<str:operation>/<int:num2>/", views.calculator, name = "calculator"),
]