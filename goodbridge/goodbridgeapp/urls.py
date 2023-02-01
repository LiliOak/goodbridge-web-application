from django.urls import path, include
from .views import RegisterView, RegisterUserInfoView, Timezones, RetrieveUserView, Goodworks
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# define the urls
urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('login/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('register/', RegisterView.as_view(), name='register'),
    path('userinfo/', RegisterUserInfoView.as_view(), name='userinfo'),
    path('timezones/', Timezones.as_view(), name='timezones'),
    path('retrieve_user/', RetrieveUserView.as_view(), name='retrieve_user'),
    path('retrieve_works/', Goodworks.as_view(), name='retrieve_work_matches')
]