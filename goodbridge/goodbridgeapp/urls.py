from django.urls import path, include
from .views import *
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
    path('retrieve_profile_picture/', RetrieveProfilePicture.as_view(), name='profilepic'),

    path('infodata/', InfoData.as_view(), name='infodata'),
    path('check_info/', CheckUserInfoFilled.as_view(), name='check_info'),


    path('retrieve_user/', RetrieveUserView.as_view(), name='retrieve_user'),
    path('update_user/', UpdateUserView.as_view(), name="update_user"),

    path('retrieve_profile_picture/', RetrieveProfilePicture.as_view(), name='profile_pic'),
    path('update-profile-picture/', upload_image, name='update_profile_pic'),

    path('goodworks/retrieve_works/', Goodworks.as_view(), name='retrieve_work_matches'),
    path('goodworks/change_workmatch_status/', DecideWorkMatch.as_view(), name='change_workmatch_status'),

    path('goodfriends/retrieve_friends/', GoodFriends.as_view(), name='retrieve_friend_matches'),
    path('goodfriends/change_friend_status/', DecideFriendMatch.as_view(), name='change_friend_status'),

    path('get_skills/', GetSkillsView.as_view(), name='get_skills'),
    path('get_user_jobs/', GetUserJobs.as_view(), name='get_user_jobs'),

]