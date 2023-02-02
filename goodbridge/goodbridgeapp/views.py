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

        return Response(dict_user)


class UpdateUserView(APIView):
    def post(self, request):

        request.data['location'] = request.data.get("location").replace(" ", "_").upper()
        user_email = request.data.get("email")
        custom_user = CustomUser.objects.get(email=user_email)
        user = User.objects.get(user=custom_user)

        serializer = UserUpdateSerializer(user, data=request.data, partial=True, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(data=serializer.data, status=status.HTTP_200_OK)


class Goodworks(APIView):

    def post(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            workmatch = WorkMatch.objects.filter(freelancer=freelancer, status=None).first()
            workpost = workmatch.job_post
            values = []
            for value in workpost.outsourcer.social_values.all():
                values.append(value.social_value_name)
            values = ', '.join(values)
        except ObjectDoesNotExist as e:
            return Response(f"{e} does not exist")

        job_context_dict = {
            'title': workpost.title,
            'work_type': workpost.work_type,
            'description': workpost.description,
            'hourly_rate': workpost.hourly_rate,
            'location': workpost.location.location,
            'outsourcer': workpost.outsourcer.user.firstname + ' ' + workpost.outsourcer.user.surname,
            'outsourcer_id': workpost.outsourcer.pk,
            'outsourcer_values': values
        }

        return Response(job_context_dict)

class reject_a_work_match(APIView):

    def post(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            work_match = WorkMatch.objects.filter(freelancer=freelancer, status=None).first()
            work_match.status=0
            work_match.save()
            return   # dodgy redirect i have no idea if this works

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist,
                JobPost.DoesNotExist) as e:
            return

class accept_a_work_match(APIView):

    def post(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            work_match = WorkMatch.objects.filter(freelancer=freelancer, status=None).first()
            work_match.status=1
            work_match.save()
            return   # dodgy redirect i have no idea if this works

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist,
                JobPost.DoesNotExist) as e:
            return
