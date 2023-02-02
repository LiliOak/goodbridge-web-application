from django.urls import path, include
from .views import RegisterView, RegisterUserInfoView, Timezones, RetrieveUserView, Goodworks, accept_a_work_match, reject_a_work_match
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
    path('goodworks/retrieve_works/', Goodworks.as_view(), name='retrieve_work_matches'),
    path('goodworks/accept_work/', accept_a_work_match.as_view(), name='accept_work_match'),
    path('goodworks/reject_work/', reject_a_work_match.as_view(), name='reject_work_match')
]