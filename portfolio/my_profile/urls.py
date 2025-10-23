from django.urls import path
from my_profile import views


app_name = "my_profile"


urlpatterns = [

    path('', views.profile, name='home'),
    path('about/', views.about, name='about'),
    path('projects/', views.projects, name='projects'),
    path('services/', views.services, name='services'),
    path('services/premium/', views.premium_service, name='premium_service'),
    path('services/standard/', views.standard_service, name='standard_service'),
    path('services/base/', views.base_service, name='base_service'),
    path('articles/', views.articles, name='articles'),
]