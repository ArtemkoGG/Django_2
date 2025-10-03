from django.urls import path
from blog import views


app_name = "blog"


urlpatterns = [

    path('', views.home_view, name='home'),


    # Сторінка перевірки досвіду користувача
    path('experience/', views.check_experience, name='experience'),


    # Сторінка популярних постів
    path('popular/', views.popular_posts, name='popular'),

    path('about/', views.about_view, name='about'),

    path('team/', views.team, name='team'),

    path('contact/', views.contact, name='contact')
]