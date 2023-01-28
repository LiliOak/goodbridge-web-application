from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import HttpResponse, JsonResponse
from django.forms.models import model_to_dict
from .serializers import UserGetSerializer, UserCreateSerializer, UserAuthSerializer, UserUpdateSerializer
from .models import *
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


def index(request):
    return HttpResponse("Hey there stranger!")

class RetrieveUserView(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        custom_user = CustomUser.objects.get(email=user_email)
        user = User.objects.get(user=custom_user)
        dict_user = model_to_dict(user, fields=('id', 'firstname', 'surname', 'time_diff_tolerance', 'timezone', 'location', 'values'))

        dict_user['timezone'] = str(dict_user.get('timezone'))
        dict_user['location'] = Location.objects.get(id=dict_user.get('location')).location
        dict_user['time_diff_tolerance'] = str(dict_user.get('time_diff_tolerance'))

        values = [str(value) for value in dict_user.get('values')]
        dict_user['values'] = str(values)
        
        return Response(dict_user)


class UpdateUserView(APIView):
    def post(self, request):

        user_email = request.data.get("email")
        custom_user = CustomUser.objects.get(email=user_email)
        user = User.objects.get(user=custom_user)
        serialiazer = UserUpdateSerializer(user, data=request.data, partial=True)
        serialiazer.is_valid()

        print(serialiazer.validated_data)

        user = serialiazer.save()
        print("----------------------------------")
        print(user)
        print("----------------------------------")

        dict_user = model_to_dict(user, fields=('id', 'firstname', 'surname', 'time_diff_tolerance', 'timezone', 'location', 'values'))

        dict_user['timezone'] = str(dict_user.get('timezone'))
        dict_user['location'] = Location.objects.get(id=dict_user.get('location')).location
        dict_user['time_diff_tolerance'] = str(dict_user.get('time_diff_tolerance'))

        values = [str(value) for value in dict_user.get('values')]
        dict_user['values'] = str(values)
        
        return Response(dict_user)