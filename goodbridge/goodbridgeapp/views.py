from django.shortcuts import redirect
from rest_framework.parsers import JSONParser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from django.core import serializers
from django.forms.models import model_to_dict
from .serializers import UserGetSerializer, UserCreateSerializer, UserAuthSerializer
from .models import User, CustomUser, Location
import json

import json
import pytz


class RegisterView(APIView):
    def post(self, request):
        serializer = UserAuthSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return JsonResponse(serializer.data)


class Timezones(APIView):
    def get(self, request):
        return JsonResponse(json.dumps(pytz.all_timezones), safe=False)


class RegisterUserInfoView(APIView):
    def post(self, request):
        serializer = UserCreateSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return JsonResponse(serializer.data)

@csrf_exempt
def users(request):
    if request.method == 'GET':
        # get all the tasks
        users = User.objects.all()
        # serialize the task data
        serializer = UserGetSerializer(users, context={'request': request}, many=True)
        # return a Json response
        return JsonResponse(serializer.data, safe=False)
    elif request.method == 'POST':
        # parse the incoming information
        data = JSONParser().parse(request)
        serializer = UserCreateSerializer(data=data, context={'request': request})
        # check if the sent information is okay
        if serializer.is_valid():
            # if okay, save it on the database
            serializer.save()
            # provide a Json Response with the data that was saved
            return JsonResponse(serializer.data, status=201)
            # provide a Json Response with the necessary error information
        return JsonResponse(serializer.errors, status=201)


def index(request):
    return HttpResponse("Hey there stranger!")

class RetrieveUserView(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        custom_user = CustomUser.objects.get(email=user_email)
        user = User.objects.get(user=custom_user)
        dict_user = model_to_dict(user, fields=('id', 'firstname', 'surname', 'time_diff_tolerance', 'timezone', 'location'))

        timezone = dict_user.get('timezone')
        dict_user['timezone'] = str(timezone)
        location_id = dict_user.get('location')
        dict_user['location'] = Location.objects.get(id=location_id).location
        time_difference = dict_user.get('time_diff_tolerance')
        dict_user['time_diff_tolerance'] = str(time_difference)

        return Response(dict_user)


