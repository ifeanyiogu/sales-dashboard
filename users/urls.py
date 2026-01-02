from django.urls import path
from . import views

urlpatterns = [
    path("login", views.loginView, name='login_user'),
    path('register', views.register, name='register'),
    path('logout', views.logoutView, name='logout_user')
]