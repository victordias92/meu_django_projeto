from django.contrib.auth import views as auth_views
from django.urls import path
from django.contrib import admin
from django.views.generic import RedirectView

from . import views




urlpatterns = [
    path('login/', views.login_view, name="login"),
    path('home/', views.home_view, name='home'),
    path('', views.home_view, name='home'),

    
]
