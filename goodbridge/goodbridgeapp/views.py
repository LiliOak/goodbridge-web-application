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


class FreelanceMatching(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        user = getUserData(user_email)
        location = user['location']
        values = user['values']
        user_id = user['id']

        # TODO: create a freelancer object
        # TODO: skill and pay rate margins ???

        skills = request.data.get('skills')
        job = request.data.get('job')
        hourly_rate = request.data.get('hourly_rate')
        # dictionary = {'location' : location.location, 'skills':skills, 'job':job, 'hourly_rate':hourly_rate}

        matching_job_posts = matchLocations(location.id, job)
        matching_entries = OutsourcerSkillSet.objects.filter(job_post__in=matching_job_posts)
        outsourcers = matching_entries.order_by().values('outsourcer').distinct()

        dictionary = {}
        for index in range(len(outsourcers)):
            outsourcer = outsourcers[index]['outsourcer']
            skills = matching_entries.filter(outsourcer=outsourcer).values('id')
            dictionary[outsourcer] = [skill['id'] for skill in skills]

        # Add them to a dictionary
        return Response(dictionary)


def matchLocations(location, job):
    # getting only those job posts that have the same location and work_type
    job_posts = JobPost.objects.filter(location=location).filter(work_type=job)
    ids = []
    for jp in job_posts:
        ids.append(jp.id)
    # returns job_posts which match with the freelancer's location and job
    return ids


def getUserData(email):
    custom_user = CustomUser.objects.get(email=email)
    user = User.objects.get(user=custom_user)
    location = user.location
    values = user.values

    return {'id':user.id, 'location': location, 'values': values}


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


