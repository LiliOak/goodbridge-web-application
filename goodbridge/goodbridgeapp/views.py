from django.shortcuts import redirect, get_object_or_404
from rest_framework import status
from rest_framework.parsers import JSONParser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from django.core import serializers
from django.forms.models import model_to_dict
from .serializers import UserGetSerializer, UserCreateSerializer, UserAuthSerializer
from .models import User, CustomUser, Location, WorkMatch, JobPost, Freelancer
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

class Goodworks(APIView):

    def view_a_work_match(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            workposts = WorkMatch.objects.filter(freelancer=freelancer, status='N/A')[10]

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist, JobPost.DoesNotExist) as e:
            return Response(f"{e} does not exist", status=status.HTTP_404_NOT_FOUND)

        job_context_dict = {}
        for workpost in workposts:
            job_context_dict[workpost.id] = {
            'title': workpost.title,
            'worktype': workpost.worktype,
            'description': workpost.description,
            'hourly_rate': workpost.hourly_rate,
            'location': workpost.location,
            'outsourcer': workpost.outsourcer.user.firstname + ' ' + workpost.outsourcer.user.surname,
            'outsourcer_values': workpost.outsourcer.values.all()
            }

        return Response(job_context_dict)

    def reject_a_work_match(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            WorkMatch.objects.first(freelancer=freelancer).update(status='no')
            return redirect('GoodBridge:MatchingGoodworks') #dodgy redirect i have no idea if this works

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist, JobPost.DoesNotExist) as e:
            return Response

    def accept_a_work_match(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            freelancer = Freelancer.objects.get(user=user)
            WorkMatch.objects.first(freelancer=freelancer).update(status='yes')
            return redirect('GoodBridge:MatchingGoodworks') #dodgy redirect i have no idea if this works

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist, JobPost.DoesNotExist) as e:
            return Response
