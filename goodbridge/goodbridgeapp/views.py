from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse, JsonResponse
from django.forms.models import model_to_dict
from .serializers import UserCreateSerializer, UserAuthSerializer, UserUpdateSerializer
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


class GetSkillsView(APIView):
    def post(self, request):
        user_job = UserJob.objects.get(user_job_name=request.data['selectedFreelanceTypes'])
        skills = serializers.serialize("json", Skill.objects.filter(user_job=user_job)) 
        return JsonResponse(skills, safe=False)
        
