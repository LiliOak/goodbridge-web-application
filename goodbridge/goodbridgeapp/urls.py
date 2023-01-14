from django.urls import path, include
from .views import RegisterView, users
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# define the urls
urlpatterns = [
    path('users/', users),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='register')
]