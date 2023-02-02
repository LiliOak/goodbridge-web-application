from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import HttpResponse, JsonResponse
from django.forms.models import model_to_dict
from django.shortcuts import render
from .serializers import UserGetSerializer, UserCreateSerializer, UserAuthSerializer
from .models import User, CustomUser, Location, WorkMatch, JobPost, Freelancer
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
        dict_user = model_to_dict(user,
                                  fields=('id', 'firstname', 'surname', 'time_diff_tolerance', 'timezone', 'location'))

        timezone = dict_user.get('timezone')
        dict_user['timezone'] = str(timezone)
        location_id = dict_user.get('location')
        dict_user['location'] = Location.objects.get(id=location_id).location
        time_difference = dict_user.get('time_diff_tolerance')
        dict_user['time_diff_tolerance'] = str(time_difference)

        return Response(dict_user)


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

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist,
                JobPost.DoesNotExist) as e:
            return Response(f"{e} does not exist", status=status.HTTP_404_NOT_FOUND)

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
            work_match = WorkMatch.objects.filter(freelancer=freelancer).first()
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
            work_match = WorkMatch.objects.filter(freelancer=freelancer).first()
            work_match.status=1
            work_match.save()
            return   # dodgy redirect i have no idea if this works

        except (CustomUser.DoesNotExist, User.DoesNotExist, Freelancer.DoesNotExist, WorkMatch.DoesNotExist,
                JobPost.DoesNotExist) as e:
            return
