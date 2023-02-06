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
        data = getUserData(user_email)
        location = data['user'].location
        user = data['user']

        skills = request.data.get('skills')
        job = request.data.get('job')
        hourly_rate = request.data.get('hourly_rate')

        freelancer = setFreelancerSkillSet(user, skills, hourly_rate)

        # TODO: skill and pay rate margins ???
        SKILL_MARGIN = 0
        # PAY_RATE_MARGIN = ?

        # Get all the outsourcers which relate to the matching job posts
        # and their corresponding skills only if there is a match in rates of pay

        matching_job_posts = matchLocations(location.id, job, hourly_rate)

        outsourcers_skill_set = getOutsourcersSkillSets(matching_job_posts)
        freelancer_skill_set = getFreelancerSkillSet(freelancer)

        for outsourcer_id in outsourcers_skill_set['skills']:
            job_post_id = outsourcers_skill_set['job_posts'][outsourcer_id]
            related_job_post = JobPost.objects.get(id=job_post_id)
            if matchSkills(outsourcers_skill_set['skills'][outsourcer_id], freelancer_skill_set, SKILL_MARGIN):
                match = matchValues(outsourcer_id, freelancer)
                if match:
                    outsourcer = Outsourcer.objects.get(id=outsourcer_id)
                    WorkMatch.objects.create(freelancer=freelancer, outsourcer=outsourcer, job_post=related_job_post, status=False)

        # Add them to a dictionary
        return Response({'matching_values': match})


# Get the matching outsourcers skills according to the matching job posts
def getOutsourcersSkillSets(matching_job_posts):
    matching_outsourcer_entries = OutsourcerSkillSet.objects.filter(job_post__in=matching_job_posts)
    outsourcers = matching_outsourcer_entries.order_by().values('outsourcer', 'job_post').distinct()

    outsourcers_skill_set = {}
    for index in range(len(outsourcers)):
        outsourcers_skill_set['skills'] = {}
        outsourcers_skill_set['job_posts'] = {}

        outsourcer_id = outsourcers[index]['outsourcer']
        skills = matching_outsourcer_entries.filter(outsourcer=outsourcer_id).values('skill')
        outsourcers_skill_set['skills'][outsourcer_id] = [skill['skill'] for skill in skills]
        outsourcers_skill_set['job_posts'][outsourcer_id] = outsourcers[index]['job_post']

    return outsourcers_skill_set


# Get the freelancer's skill set
def getFreelancerSkillSet(freelancer):
    matching_freelancer_entries = FreelancerSkillSet.objects.filter(freelancer=freelancer).values('skill')
    freelancer_skill_set = [skill['skill'] for skill in matching_freelancer_entries]
    return freelancer_skill_set


# Set the freelancer skill set
def setFreelancerSkillSet(user, skills, hourly_rate):
    freelancer = Freelancer.objects.create(user=user, hourly_rate=hourly_rate)
    for skill in skills:
        skill = Skill.objects.get(id=skill)
        FreelancerSkillSet.objects.create(freelancer=freelancer, skill=skill)

    return freelancer


# Match outsourcer and freelancer according to social values
def matchValues(outsourcer_id, freelancer):
    freelancer_user = freelancer.user
    freelancer_values = freelancer_user.values
    outsourcer = Outsourcer.objects.get(id=outsourcer_id)
    outsourcer_values = outsourcer.social_values

    outsourcer_set_values = set()
    for value in outsourcer_values.all():
        outsourcer_set_values.add(value.id)

    freelancer_set_values = set()
    for value in freelancer_values.all():
        freelancer_set_values.add(value.id)

    matching_values = outsourcer_set_values.intersection(freelancer_set_values)

    # To be refactored
    if len(matching_values) > 0:
        return True
    else:
        return False


# Match outsourcer and freelancer according to skills
def matchSkills(outsourcer_skill_set, freelancer_skill_set, skill_margin):
    outsourcer_skills = set(outsourcer_skill_set)
    freelancer_skills = set(freelancer_skill_set)

    skill_match = outsourcer_skills.intersection(freelancer_skills)
    skill_match_percentage = len(skill_match) / len(outsourcer_skills)

    if skill_match_percentage > skill_margin:
        return True
    else:
        return False


# Match according to pay rate
def matchRateOfPay(outsourcer_h_rate, freelancer_h_rate):
    return outsourcer_h_rate + 1 >= freelancer_h_rate >= outsourcer_h_rate - 1


# Match according to location => job type => rate of pay
def matchLocations(location, job, freelancer_hourly_rate):
    # getting only those job posts that have the same location and work_type
    job_posts = JobPost.objects.filter(location=location).filter(roles__user_job_name=job)
    ids = []
    for jp in job_posts:
        if matchRateOfPay(jp.hourly_rate, freelancer_hourly_rate):
            ids.append(jp.id)
    # returns job_posts which match with the freelancer's location and job
    return ids


# Get the user according to the email passed
def getUserData(email):
    custom_user = CustomUser.objects.get(email=email)
    user = User.objects.get(user=custom_user)
    return {'user': user}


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


