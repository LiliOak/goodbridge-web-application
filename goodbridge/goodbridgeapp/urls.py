from django.urls import path
from goodbridgeapp import views

# define the urls
urlpatterns = [
    path('users/', views.users),
]