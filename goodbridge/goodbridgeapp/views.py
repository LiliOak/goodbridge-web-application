from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse, JsonResponse
from django.forms.models import model_to_dict
from django.core.exceptions import ObjectDoesNotExist
from .serializers import UserGetSerializer, UserCreateSerializer, UserAuthSerializer, UserUpdateSerializer
from .models import *
from django.core import serializers
import json
import pytz
from django.db.models import Q
from PIL import Image
import base64
from django.core.files.base import ContentFile
from django.views.decorators.csrf import csrf_exempt


class RegisterView(APIView):
    def post(self, request):
        serializer = UserAuthSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return JsonResponse(serializer.data)


class InfoData(APIView):
    def get(self, request):
        values = serializers.serialize("json", SocialValue.objects.all())
        data = {'timezones': json.dumps(pytz.all_timezones), 'values': values}
        return JsonResponse(data, safe=False)


class RegisterUserInfoView(APIView):
    def post(self, request):
        serializer = UserCreateSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return JsonResponse(serializer.data)


class CheckUserInfoFilled(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        custom_user = CustomUser.objects.get(email=user_email)
        isUserInfoFilled = custom_user.is_userinfo_filled
        return Response({'isUserInfoFilled' : isUserInfoFilled})


def index(request):
    return HttpResponse("Hey there stranger!")


class RetrieveUserView(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        custom_user = CustomUser.objects.get(email=user_email)
        user = User.objects.get(user=custom_user)
        dict_user = model_to_dict(user, fields=('id', 'firstname', 'surname', 'timezone', 'location', 'values'))

        dict_user['timezone'] = str(dict_user.get('timezone'))
        dict_user['location'] = Location.objects.get(id=dict_user.get('location')).location
        dict_user['time_diff_tolerance'] = str(dict_user.get('time_diff_tolerance'))

        values = [str(value) for value in dict_user.get('values')]
        dict_user['values'] = str(values)

        dict_user['picture_url'] = "../" + user.picture.url[user.picture.url.find("asset")::]

        return Response(dict_user)


class UpdateUserView(APIView):
    @csrf_exempt
    def post(self, request):
        request.data['location'] = request.data.get("location").replace(" ", "_").upper()
        user_email = request.data.get("email")
        custom_user = CustomUser.objects.get(email=user_email)
        user = User.objects.get(user=custom_user)

        serializer = UserUpdateSerializer(user, data=request.data, partial=True, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()

        image_data = request.data.get('image')
        if image_data is not None:
            image_data = base64.b64decode(image_data.split(",")[1])
            if "default" not in user.picture.path:
                os.remove(user.picture.path)
            image_name = os.path.join("profile_pics", str(user.pk) + ".jpg")
            user.picture.save(image_name, ContentFile(image_data))

        return Response(data=serializer.data, status=status.HTTP_200_OK)


from django.conf import settings
from django.http import JsonResponse


class RetrieveUserPicture(APIView):
    def get(self, request):
        try:
            user_email = request.query_params['email']
            custom_user = CustomUser.objects.get(email=user_email)
            user = User.objects.get(user=custom_user)

            with open(user.picture.path, 'rb') as f:
                image_data = f.read()

            image = Image.open(user.picture.path)
            content_type = image.get_format_mimetype() #FOR SOME FUCKING REASON THIS IS VITAL SO DO NOT!! GET!!! RID!!!!!

            return HttpResponse(image_data, content_type=content_type)


        except ObjectDoesNotExist as e:
            return Response(f"{e}")



class Goodworks(APIView):

    def post(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            workmatch = WorkMatch.objects.filter(freelancer=freelancer, status=None).first()
            if workmatch == None:
                return Response("No matches.")

            workpost = workmatch.job_post
            values = []
            for value in workpost.outsourcer.social_values.all():
                values.append(value.social_value_name)
            values = ', '.join(values)
        except ObjectDoesNotExist as e:
            return Response(f"{e}")

        job_context_dict = {
            'title': workpost.title,
            'work_type': workpost.work_type,
            'description': workpost.description,
            'hourly_rate': workpost.hourly_rate,
            'location': workpost.location.location,
            'outsourcer': workpost.outsourcer.user.firstname + ' ' + workpost.outsourcer.user.surname,
            'outsourcer_id': workpost.outsourcer.pk,
            'outsourcer_values': values,
            'user_id': user.pk,
            'job_id': workpost.pk,
        }

        return Response(job_context_dict)


class DecideWorkMatch(APIView):

    def post(self, request):
        try:
            user = User.objects.get(user=request.data.get('user_id'))
            freelancer = Freelancer.objects.get(user=user)
            work_match = WorkMatch.objects.get(freelancer=freelancer, job_post_id=request.data.get('job_id'))
            work_match.status = request.data.get('status')
            work_match.save()
            return Response(status=status.HTTP_200_OK)

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist,
                JobPost.DoesNotExist) as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class GoodFriends(APIView):

    def post(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            friend_match = FriendMatch.objects.filter((Q(user1=user) & Q(status_user1=None)) | (Q(user2=user) & Q(status_user2=None))).first()
            if friend_match == None:
                return Response("No matches.")

            if friend_match.user2==user:
                friend = friend_match.user1
            else:
                friend = friend_match.user2

            values = []
            for value in friend.values.all():
                values.append(value.social_value_name)

            values = ', '.join(values)
        except ObjectDoesNotExist as e:
            return Response(f"{e} does not exist")

        friend_context_dict = {
            'name': friend.firstname + ' ' + friend.surname,
            'values': values,
            'location': friend.location.location,
            'timezone': str(friend.timezone),
            'timezone_difference': str(friend.time_diff_tolerance)[:5:],
            'friend_id': friend.pk,
            'user_id': user.pk
        }

        return Response(friend_context_dict)


class DecideFriendMatch(APIView):

    def post(self, request):
        try:
            user = User.objects.get(pk=request.data.get('user_id'))
            friend = User.objects.get(pk=request.data.get('friend_id'))
            friend_match = FriendMatch.objects.get((Q(user1=user) & Q(user2=friend)) | (Q(user1=friend) & Q(user2=user)))

            if friend_match.user1.pk==request.data.get('user_id'):
                friend_match.status_user2 = request.data.get('user_status')
            else:
                friend_match.status_user1 = request.data.get('user_status')

            friend_match.save()
            return Response(status=status.HTTP_200_OK)

        except (CustomUser.DoesNotExist, User.DoesNotExist, FriendMatch.DoesNotExist) as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class GetSkillsView(APIView):
    def post(self, request):
        user_job = UserJob.objects.get(user_job_name=request.data['selectedFreelanceTypes'])
        skills = serializers.serialize("json", Skill.objects.filter(user_job=user_job))
        return JsonResponse(skills, safe=False)


class GetUserJobs(APIView):
    def get(self, request):
        user_jobs = UserJob.objects.all()
        user_jobs_strings = [str(job) for job in user_jobs]

        return Response(user_jobs_strings, status=status.HTTP_200_OK)
