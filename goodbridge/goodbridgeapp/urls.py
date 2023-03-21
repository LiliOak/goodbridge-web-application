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
    path('isadmin/', IsAdmin.as_view(), name='is_admin'),

    path('infodata/', InfoData.as_view(), name='infodata'),
    path('check_info/', CheckUserInfoFilled.as_view(), name='check_info'),

    path('retrieve_user/', RetrieveUserView.as_view(), name='retrieve_user'),
    path('update_user/', UpdateUserView.as_view(), name='update_user'),
    path('goodworks-match/', GoodWorksMatching.as_view(), name='goodworks_alg'),
    path('goodfriends-match/', GoodFriendsMatching.as_view(), name='goodfriends_alg'),

    path('retrieve_user_picture/', RetrieveUserPicture.as_view(), name='retrieve_user_picture'),

    path('update_newsletter/', UpdateNewsletter.as_view(), name='update_newsletter'),

    path('goodworks/retrieve_works/', Goodworks.as_view(), name='retrieve_work_matches'),
    path('goodworks/change_workmatch_status/', DecideWorkMatch.as_view(), name='change_workmatch_status'),

    path('goodfriends/retrieve_friends/', GoodFriends.as_view(), name='retrieve_friend_matches'),
    path('goodfriends/change_friend_status/', DecideFriendMatch.as_view(), name='change_friend_status'),

    path('get_skills/', GetSkillsView.as_view(), name='get_skills'),
    path('get_user_jobs/', GetUserJobs.as_view(), name='get_user_jobs'),
    path('get_freelancer_and_outsourcer_if_exists', GetFreelancerAndOutsourcerIfExists.as_view(), name='get_freelancer_and_outsourcer_if_exists'),
    path('get_job_post', GetJobPost.as_view(), name='get_job_post'),
    path('get_accepted_matches', GetAcceptedMatches.as_view(), name='get_accepted_matches'),
    path('unmatch', Unmatch.as_view(), name='unmatch'),
    path('get_friends', GetFriendsView.as_view(), name='get_friends'),
    path('unfriend', Unfriend.as_view(), name='unfriend'),
]