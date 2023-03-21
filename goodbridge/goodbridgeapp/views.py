import datetime

from django.utils.dateparse import parse_datetime
from rest_framework.permissions import IsAdminUser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponse, JsonResponse
from django.forms.models import model_to_dict
from django.core.exceptions import ObjectDoesNotExist
from .serializers import UserCreateSerializer, UserAuthSerializer, UserUpdateSerializer
from .models import *
from django.core import serializers
from django.shortcuts import get_object_or_404, render
import json
import pytz
from PIL import Image
import base64
from django.core.files.base import ContentFile
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q

SKILL_MARGIN = 0.20
PAY_RATE_MARGIN = 0.20

GOODWORKS_TIME_ZONE_SCORE_WEIGHT = 0.10
GOODWORKS_SKILL_SCORE_WEIGHT = 0.45
GOODWORKS_SOCIAL_VALUE_SCORE_WEIGHT = 0.45

REQUIRED_SKILL_WEIGHT = 0.60
OPTIONAL_SKILL_WEIGHT = 0.35
OTHER_SKILL_WEIGHT = 0.05

MAX_SOCIAL_VALUE_SELECTION_COUNT = 6


def index(request):
    return render(request, template_name='index.html')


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


class IsAdmin(APIView):
    permission_classes = [IsAdminUser]

    def post(self, request):
        email = request.data.get('email')
        admin = False
        if email == "emma@goodbridge.work":
            admin = True
        return Response({'admin': admin})


class UpdateNewsletter(APIView):
    def get(self, request):
        latest = Newsletter.objects.order_by('-date').first()
        return Response({'content': latest.content, 'date': latest.date.strftime("%m/%d/%Y")})

    def post(self, request):
        date = request.data.get('date')
        content = request.data.get('content')
        date = parse_datetime(date)
        Newsletter.objects.get_or_create(date=date, content=content)
        return Response(status=status.HTTP_200_OK)

class RegisterUserInfoView(APIView):
    def post(self, request):
        try:
            serializer = UserCreateSerializer(data=request.data, context={'request': request})
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return JsonResponse(serializer.data)
        
        except CustomUser.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class GoodFriendsMatching(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        user = getUserData(user_email)

        location_string = request.data.get('location').upper().replace(' ', '_')
        location = get_object_or_404(Location, location=location_string)
        work_type_string = request.data.get('work_type')
        values_strings = request.data.get('values')

        user_job = get_object_or_404(UserJob, user_job_name=work_type_string)
        user.work_of_interest = user_job
        user.location = location
        for value in values_strings:
            value_object = get_object_or_404(SocialValue, social_value_name=value)
            if not user.values.filter(social_value_name=value).exists():
                user.values.add(value_object)
        user.save()

        matched_by_location = getMatchingUsersByLocation(location)
        matched_by_work_type = getMatchingUsersByWork(work_type_string, matched_by_location)
        matched_by_values = getMatchingByValues(values_strings, matched_by_work_type)

        for matched in matched_by_values:
            if user != matched:
                try:
                    FriendMatch.objects.get(Q(user1=matched) | Q(user1=user), Q(user2=matched) | Q(user2=user))
                except FriendMatch.DoesNotExist:
                    matching_score = calculateGoodFriendsScore(user, matched)
                    FriendMatch.objects.create(user1=user, user2=matched, score=matching_score)

        result = False
        if len(matched_by_values) > 0:
            result = True
        return Response({'match': result}, status=status.HTTP_200_OK)


def getMatchingUsersByLocation(location):
    matching_users = User.objects.filter(location=location)
    return matching_users


def getMatchingUsersByWork(work_type, users):
    matching_users = users.filter(work_of_interest__user_job_name=work_type)
    return matching_users


def getMatchingByValues(values, users):
    matching_users = users.filter(values__social_value_name__in=values)
    return matching_users


def calculateGoodFriendsScore(user1, user2):
    user1_values = user1.values
    user2_values = user2.values

    user1_set_values = set()
    for value in user1_values.all():
        user1_set_values.add(value.id)

    user2_set_values = set()
    for value in user2_values.all():
        user2_set_values.add(value.id)

    matching_values = user1_set_values.intersection(user2_set_values)
    score = len(matching_values) / MAX_SOCIAL_VALUE_SELECTION_COUNT

    return score


class GoodWorksMatching(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        user = getUserData(user_email)
        matching_type = request.GET.get('type', None)

        result = False
        if matching_type == 'freelancer':
            result = matchWithOutsourcers(request, user)
        else:
            result = matchWithFreelancers(request, user)

        return Response({'type': result})


def createJobPostValues(values, job_post):
    for value in values:
        value_object = get_object_or_404(SocialValue, id=value)
        if value_object not in job_post.social_values.all():
            job_post.social_values.add(value_object.id)

    return job_post


def matchWithFreelancers(request, user):
    job_title = request.data.get('title')
    job_description = request.data.get('description')
    job_location = request.data.get('location').upper().replace(' ', '_')
    job_location = get_object_or_404(Location, location=job_location)
    job_pay_range = request.data.get('pay_range')
    job = request.data.get('job')

    job_skills_must_haves = request.data.get('must_have_skills')
    must_haves = [get_object_or_404(Skill, skill_name=mhs, user_job__user_job_name=job).id for mhs in job_skills_must_haves]
    job_skills_could_haves = request.data.get('nice_have_skills')
    could_haves = [get_object_or_404(Skill, skill_name=cds, user_job__user_job_name=job).id for cds in job_skills_could_haves]
    not_wanted_skills = getNotSelectedRelevantSkills(must_haves=must_haves, could_haves=could_haves)

    outsourcer_company = request.data.get('company')
    outsourcer = Outsourcer.objects.get_or_create(user=user)[0]
    outsourcer.company = outsourcer_company
    outsourcer.save()
    values_strings = request.data.get('values')
    values = [get_object_or_404(SocialValue, social_value_name=vs).id for vs in values_strings]

    time_diff_tolerance = timeDifferenceTolerance(request.data.get('time_difference'))

    id = request.data.get('id')
    if id != '':
        job_post = JobPost.objects.get(id=id)
        job_post.title = job_title
        job_post.location = job_location
        job_post.hourly_rate = job_pay_range
        job_post.description = job_description
        job_post.time_diff_tolerance = time_diff_tolerance
        job_post.job_types.set([])
        user_job = UserJob.objects.get(user_job_name=job)
        job_post.job_types.add(user_job)
        job_post.social_values.set([])

        for value in values:
            job_post.social_values.add(value)

        job_post.save()

        job_post.outsourcer.company = outsourcer_company
        job_post.outsourcer.save()

    else:
        job_post = JobPost.objects.get_or_create(outsourcer=outsourcer, title=job_title, location=job_location,
                                                 hourly_rate=job_pay_range, description=job_description,
                                                 time_diff_tolerance=time_diff_tolerance)[0]
        job_post = createJobPostValues(values, job_post)

    job_object = get_object_or_404(UserJob, user_job_name=job)
    job_post.job_types.add(job_object.id)

    # delete all job post skills
    job_post_skills = OutsourcerSkillSet.objects.filter(job_post=job_post)
    for skill in job_post_skills:
        skill.delete()
    setOutsourcerSkillSet(job_post, must_have_skills=must_haves, could_have_skills=could_haves)
    matching_freelancers = getMatchingFreelancerIDs(job_post)

    if not matching_freelancers:
        return False

    freelancers_skill_set = getFreelancersSkillSets(matching_freelancers)

    outsourcer_timezone = outsourcer.user.timezone
    outsourcer_time_diff_tolerance = job_post.time_diff_tolerance
    freelancer_time_data = getFreelancerTimeData(matching_freelancers)

    result = False
    for freelancer_id in freelancers_skill_set:
        freelancer = get_object_or_404(Freelancer, id=freelancer_id)
        if freelancer.user == outsourcer.user:
            continue

        time_zone_match, time_zone_score = matchTimeZones(
            freelancer_time_zone=freelancer_time_data['time_zones'][freelancer_id],
            freelancer_time_diff_tolerance=freelancer_time_data['time_diff_tolerances'][freelancer_id],
            outsourcer_time_zone=outsourcer_timezone,
            job_post_time_diff_tolerance=outsourcer_time_diff_tolerance)

        if not time_zone_match:
            continue

        skills_match, skill_score = matchSkills(
            freelancer_skill_set=freelancers_skill_set[freelancer_id],
            outsourcer_skill_set_must_haves=must_haves,
            outsourcer_skill_set_could_haves=could_haves,
            outsourcer_skill_set_others=not_wanted_skills)

        if not skills_match:
            continue

        values_match, social_value_score = matchValues(job_post=job_post, freelancer=freelancer)

        if not values_match:
            continue

        matching_score = GOODWORKS_TIME_ZONE_SCORE_WEIGHT * time_zone_score + GOODWORKS_SKILL_SCORE_WEIGHT * skill_score + GOODWORKS_SOCIAL_VALUE_SCORE_WEIGHT * social_value_score
        WorkMatch.objects.get_or_create(
            freelancer=freelancer, outsourcer=outsourcer, job_post=job_post, score=matching_score)
        result = True
    return result


def matchWithOutsourcers(request, user):
    skills_strings = request.data.get('skills')
    skills = [get_object_or_404(Skill, skill_name=ss).id for ss in skills_strings]

    jobs = request.data.get('freelanceTypes')
    hourly_rate = request.data.get('pay_range')  # refactor this
    
    freelancer = Freelancer.objects.get_or_create(user=user)[0]
    freelancer.hourly_rate = hourly_rate
    freelancer.work_types.set([])
    freelancer.time_diff_tolerance = timeDifferenceTolerance(request.data.get('time_difference'))

    for job in jobs:
        job_id = UserJob.objects.get(user_job_name=job)
        freelancer.work_types.add(job_id)
    freelancer.save()

    # delete all freelancer skills
    freelancer_skills = FreelancerSkillSet.objects.filter(freelancer=freelancer)
    for skill in freelancer_skills:
        skill.delete()

    setFreelancerSkillSet(freelancer, skills)

    # Get all the outsourcers which relate to the matching job posts
    # and their corresponding skills only if there is a match in rates of pay
    matching_job_posts = getMatchingJobIDs(freelancer, jobs)

    outsourcers_skill_set = getOutsourcersSkillSets(matching_job_posts)
    freelancer_skill_set = skills

    freelancer_timezone = freelancer.user.timezone
    freelancer_time_diff_tolerance = freelancer.time_diff_tolerance
    outsourcer_time_data = getOutsourcerTimeData(matching_job_posts)

    # Add them to a dictionary
    result = False
    for outsourcer_id in outsourcers_skill_set['skills']:
        outsourcer = get_object_or_404(Outsourcer, id=outsourcer_id)
        if freelancer.user == outsourcer.user:
            continue

        job_post_id = outsourcers_skill_set['job_posts'][outsourcer_id]
        related_job_post = get_object_or_404(JobPost, id=job_post_id)

        time_zone_match, time_zone_score = matchTimeZones(
            freelancer_time_zone=freelancer_timezone,
            freelancer_time_diff_tolerance=freelancer_time_diff_tolerance,
            outsourcer_time_zone=outsourcer_time_data['time_zones'][outsourcer_id],
            job_post_time_diff_tolerance=outsourcer_time_data['time_diff_tolerances'][related_job_post.id])

        if not time_zone_match:
            continue

        skills_match, skill_score = matchSkills(
            outsourcer_skill_set_must_haves=outsourcers_skill_set['skills'][outsourcer_id]['must_haves'],
            outsourcer_skill_set_could_haves=outsourcers_skill_set['skills'][outsourcer_id]['could_haves'],
            outsourcer_skill_set_others=outsourcers_skill_set['skills'][outsourcer_id]['others'],
            freelancer_skill_set=freelancer_skill_set)

        if not skills_match:
            continue

        values_match, social_value_score = matchValues(job_post=related_job_post, freelancer=freelancer)

        if not values_match:
            continue

        matching_score = GOODWORKS_TIME_ZONE_SCORE_WEIGHT * time_zone_score + GOODWORKS_SKILL_SCORE_WEIGHT * skill_score + GOODWORKS_SOCIAL_VALUE_SCORE_WEIGHT * social_value_score
        WorkMatch.objects.get_or_create(
            freelancer=freelancer, outsourcer=outsourcer, job_post=related_job_post, score=matching_score)
        result = True
    return result


def timeDifferenceTolerance(time_diff_tolerance_string):
    if time_diff_tolerance_string == "My Timezone only":
        time_diff_tolerance_string = '00:00'
    elif time_diff_tolerance_string == "Any":
        time_diff_tolerance_string = None

    if time_diff_tolerance_string:
        time_diff_tolerance_string += ':00'
        time_diff_tolerance = datetime.datetime.strptime(time_diff_tolerance_string, '%H:%M:%S').time()
    else:
        time_diff_tolerance = time_diff_tolerance_string

    return time_diff_tolerance


def convertVariousTimeObjectsToSecondCount(time_object):
    if isinstance(time_object, datetime.datetime) or isinstance(time_object, datetime.time):
        time_object = datetime.timedelta(hours=time_object.hour,
                                         minutes=time_object.minute,
                                         seconds=time_object.second)
    if isinstance(time_object, datetime.timedelta):
        return time_object.total_seconds()
    else:
        raise ValueError("Expected a datetime.datetime, datetime.time or datetime.timedelta object.")


def matchTimeZones(outsourcer_time_zone, job_post_time_diff_tolerance, freelancer_time_zone,
                   freelancer_time_diff_tolerance):
    freelancer_dummy_datetime = datetime.datetime(2023, 1, 1, 0, 0, 0, 0, tzinfo=freelancer_time_zone)
    outsourcer_dummy_datetime = datetime.datetime(2023, 1, 1, 0, 0, 0, 0, tzinfo=outsourcer_time_zone)

    freelancer_tdt_seconds = convertVariousTimeObjectsToSecondCount(freelancer_time_diff_tolerance)
    outsourcer_tdt_seconds = convertVariousTimeObjectsToSecondCount(job_post_time_diff_tolerance)

    if not freelancer_time_diff_tolerance or not job_post_time_diff_tolerance:
        min_tdt_seconds = datetime.timedelta(days=2)
    else:
        min_tdt_seconds = min(freelancer_tdt_seconds, outsourcer_tdt_seconds)

    time_zone_diff = abs(
        freelancer_dummy_datetime.astimezone(datetime.timezone.utc) - outsourcer_dummy_datetime.astimezone(
            datetime.timezone.utc)).total_seconds()

    if freelancer_tdt_seconds != 0:
        freelancer_score_half = (freelancer_tdt_seconds - time_zone_diff) / freelancer_tdt_seconds
    else:
        freelancer_score_half = 1 if time_zone_diff == 0 else 0

    if outsourcer_tdt_seconds != 0:
        outsourcer_score_half = (outsourcer_tdt_seconds - time_zone_diff) / outsourcer_tdt_seconds
    else:
        outsourcer_score_half = 1 if time_zone_diff == 0 else 0

    time_zone_score = 0.5 * freelancer_score_half + 0.5 * outsourcer_score_half

    return time_zone_diff <= min_tdt_seconds, time_zone_score


def getFreelancersSkillSets(matching_freelancers):
    matching_freelance_entries = FreelancerSkillSet.objects.filter(freelancer__in=matching_freelancers)
    freelancers = matching_freelance_entries.order_by().values('freelancer').distinct()

    freelancers_skill_set = {}
    for index in range(len(freelancers)):
        freelancer_id = freelancers[index]['freelancer']
        skills = matching_freelance_entries.filter(freelancer=freelancer_id).values('skill')
        freelancers_skill_set[freelancer_id] = [skill['skill'] for skill in skills]

    return freelancers_skill_set


# Get the matching outsourcers skills according to the matching job posts
def getOutsourcersSkillSets(matching_job_posts):
    matching_outsourcer_entries = OutsourcerSkillSet.objects.filter(job_post__in=matching_job_posts)
    outsourcers = matching_outsourcer_entries.order_by().values('outsourcer', 'job_post').distinct()

    outsourcers_skill_set = {'skills': {}, 'job_posts': {}}
    for index in range(len(outsourcers)):
        outsourcer_id = outsourcers[index]['outsourcer']
        outsourcers_skill_set['skills'][outsourcer_id] = {}
        outsourcers_skill_set['job_posts'][outsourcer_id] = {}

        wanted_skills = matching_outsourcer_entries.filter(outsourcer=outsourcer_id).values('skill', 'required')
        outsourcers_skill_set['skills'][outsourcer_id]['must_haves'] = [skill['skill'] for skill in wanted_skills if
                                                                        skill['required']]
        outsourcers_skill_set['skills'][outsourcer_id]['could_haves'] = [skill['skill'] for skill in wanted_skills if
                                                                         not skill['required']]

        not_wanted_skills = getNotSelectedRelevantSkills(
            must_haves=outsourcers_skill_set['skills'][outsourcer_id]['must_haves'],
            could_haves=outsourcers_skill_set['skills'][outsourcer_id]['could_haves']
        )
        outsourcers_skill_set['skills'][outsourcer_id]['others'] = [skill for skill in not_wanted_skills]
        outsourcers_skill_set['job_posts'][outsourcer_id] = outsourcers[index]['job_post']

    return outsourcers_skill_set


def getNotSelectedRelevantSkills(must_haves, could_haves):
    selected_skills = set(must_haves).union(set(could_haves))
    selected_skill_objects = Skill.objects.filter(id__in=selected_skills)
    related_user_jobs = set([skill.user_job for skill in selected_skill_objects])
    all_skills = Skill.objects.filter(user_job__in=related_user_jobs)
    not_selected_skills = set(all_skills).difference(selected_skills)
    return not_selected_skills


def getFreelancerTimeData(matching_freelancers):
    time_data = {'time_zones': {}, 'time_diff_tolerances': {}}
    for freelancer_id in matching_freelancers:
        freelancer = Freelancer.objects.get_or_create(id=freelancer_id)[0]
        time_data['time_zones'][freelancer.id] = freelancer.user.timezone
        time_data['time_diff_tolerances'][freelancer.id] = freelancer.time_diff_tolerance

    return time_data


def getOutsourcerTimeData(matching_job_posts):
    time_data = {'time_zones': {}, 'time_diff_tolerances': {}}
    for job_post_id in matching_job_posts:
        job_post = JobPost.objects.get_or_create(id=job_post_id)[0]
        outsourcer = job_post.outsourcer
        time_data['time_zones'][outsourcer.id] = outsourcer.user.timezone
        time_data['time_diff_tolerances'][job_post_id] = JobPost.objects.get(id=job_post_id).time_diff_tolerance

    return time_data


# Set the freelancer skill set
def setFreelancerSkillSet(freelancer, skills):
    for skill in skills:
        skill = get_object_or_404(Skill, id=skill)
        FreelancerSkillSet.objects.get_or_create(freelancer=freelancer, skill=skill)


def setOutsourcerSkillSet(job_post, must_have_skills, could_have_skills):
    outsourcer = job_post.outsourcer
    for skill in must_have_skills:
        skill = get_object_or_404(Skill, id=skill)
        OutsourcerSkillSet.objects.get_or_create(job_post=job_post, outsourcer=outsourcer, skill=skill, required=True)

    for skill in could_have_skills:
        if skill in must_have_skills:
            continue  # overlapping skills are allowed but should not be duplicated
        skill = get_object_or_404(Skill, id=skill)
        OutsourcerSkillSet.objects.get_or_create(job_post=job_post, outsourcer=outsourcer, skill=skill, required=False)


# Match outsourcer and freelancer according to social values
def matchValues(job_post, freelancer):
    freelancer_values = freelancer.user.values
    job_post_values = job_post.social_values

    job_post_set_values = set()
    for value in job_post_values.all():
        job_post_set_values.add(value.id)

    freelancer_set_values = set()
    for value in freelancer_values.all():
        freelancer_set_values.add(value.id)

    matching_values = job_post_set_values.intersection(freelancer_set_values)
    social_value_score = len(matching_values) / MAX_SOCIAL_VALUE_SELECTION_COUNT

    return social_value_score > 0, social_value_score


# Match outsourcer and freelancer according to skills
def matchSkills(outsourcer_skill_set_must_haves, outsourcer_skill_set_could_haves, outsourcer_skill_set_others,
                freelancer_skill_set):
    outsourcer_must_haves = set(outsourcer_skill_set_must_haves)
    outsourcer_could_haves = set(outsourcer_skill_set_could_haves)
    outsourcer_others = set(outsourcer_skill_set_others)
    freelancer_skills = set(freelancer_skill_set)
    must_haves_match_rate = could_haves_match_rate = others_match_rate = 1

    if len(outsourcer_must_haves) > 0:
        must_haves_match_rate = len(outsourcer_must_haves.intersection(freelancer_skills)) / len(outsourcer_must_haves)
    if len(outsourcer_could_haves) > 0:
        could_haves_match_rate = len(outsourcer_could_haves.intersection(freelancer_skills)) / len(outsourcer_could_haves)
    if len(outsourcer_others) > 0:
        others_match_rate = len(outsourcer_others.intersection(freelancer_skills)) / len(outsourcer_others)

    wanted_skills = outsourcer_must_haves.union(outsourcer_could_haves)
    skill_match_must_haves = freelancer_skills.intersection(outsourcer_must_haves)
    skill_match_wanted = freelancer_skills.intersection(wanted_skills)
    skill_match_wanted_percentage = len(skill_match_wanted) / len(wanted_skills)

    matched = len(skill_match_must_haves) > 0 and skill_match_wanted_percentage >= SKILL_MARGIN
    skill_score = REQUIRED_SKILL_WEIGHT * must_haves_match_rate + OPTIONAL_SKILL_WEIGHT * could_haves_match_rate + OTHER_SKILL_WEIGHT * others_match_rate

    return matched, skill_score


# Match according to pay rate
def matchRateOfPay(outsourcer_pay_rate, freelancer_pay_rate):
    outsourcer_pay_range = outsourcer_pay_rate.replace("£", "")
    freelancer_pay_range = freelancer_pay_rate.replace("£", "")

    if outsourcer_pay_rate.__contains__('+'):
        outsourcer_pay_range = [float(outsourcer_pay_range.replace('+', ''))]
        outsourcer_pay_range[0] *= (1.0 - PAY_RATE_MARGIN)
    else:
        outsourcer_pay_range = [float(number) for number in outsourcer_pay_range.split('-')]

    if freelancer_pay_rate.__contains__('+'):
        freelancer_pay_range = [float(freelancer_pay_range.replace('+', ''))]
    else:
        freelancer_pay_range = [float(number) for number in freelancer_pay_range.split('-')]

    if len(outsourcer_pay_range) == len(freelancer_pay_range) == 1:
        return True
    elif len(outsourcer_pay_range) == 2 and len(freelancer_pay_range) == 1:
        outsourcer_pay_range[0] *= (1.0 - PAY_RATE_MARGIN)
        outsourcer_pay_range[1] *= (1.0 + PAY_RATE_MARGIN)
        return outsourcer_pay_range[0] <= freelancer_pay_range[0] <= outsourcer_pay_range[1]
    elif len(outsourcer_pay_range) == 1 and len(freelancer_pay_range) == 2:
        return freelancer_pay_range[0] <= outsourcer_pay_range[0] <= freelancer_pay_range[1]
    else:
        outsourcer_pay_range[0] *= (1.0 - PAY_RATE_MARGIN)
        outsourcer_pay_range[1] *= (1.0 + PAY_RATE_MARGIN)
        return outsourcer_pay_range[0] <= freelancer_pay_range[0] <= outsourcer_pay_range[1] \
               or outsourcer_pay_range[0] <= freelancer_pay_range[1] <= outsourcer_pay_range[1]


# Match according to location => job type => rate of pay
def getMatchingJobIDs(freelancer, jobs):
    # getting only those job posts that have the same work_type
    job_posts = JobPost.objects.filter(job_types__user_job_name__in=jobs)
    matching_ids = []
    for jp in job_posts:
        if not matchRateOfPay(jp.hourly_rate, freelancer.hourly_rate):
            continue

        matching_ids.append(jp.id)

    return matching_ids


def getMatchingFreelancerIDs(job_post):  # add a job check - would required db changes
    matching_freelancers = []
    for freelancer in Freelancer.objects.all():
        matching_freelancers.append(freelancer)

    return [fl.id for fl in matching_freelancers if matchRateOfPay(job_post.hourly_rate, fl.hourly_rate)]


# Get the user according to the email passed
def getUserData(email):
    custom_user = CustomUser.objects.get(email=email)
    user = get_object_or_404(User, user=custom_user)
    return user


class CheckUserInfoFilled(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        custom_user = CustomUser.objects.get(email=user_email)
        is_user_info_filled = custom_user.is_userinfo_filled
        return Response({'isUserInfoFilled': is_user_info_filled})


class RetrieveUserView(APIView):
    def post(self, request):
        user_email = request.data.get('email')
        user = getUserData(user_email)
        dict_user = model_to_dict(user, fields=('id', 'firstname', 'surname', 'timezone', 'location', 'values', 'time_diff_tolerance'))

        dict_user['timezone'] = str(dict_user.get('timezone'))
        dict_user['location'] = Location.objects.get(id=dict_user.get('location')).location
        dict_user['time_diff_tolerance'] = str(dict_user.get('time_diff_tolerance'))

        values = [str(value) for value in dict_user.get('values')]
        dict_user['values'] = str(values)

        dict_user['picture_url'] = "../" + user.picture.url[user.picture.url.find("asset")::]

        dict_user['work_of_interest'] = str(user.work_of_interest)
        return Response(dict_user)


class UpdateUserView(APIView):
    @csrf_exempt
    def post(self, request):
        request.data['location'] = request.data.get("location").replace(" ", "_").upper()
        user_email = request.data.get("email")
        user = getUserData(user_email)

        serializer = UserUpdateSerializer(user, data=request.data, partial=True, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()

        image_data = request.data.get('image')
        if image_data is not None and image_data != '':
            image_data = base64.b64decode(image_data.split(",")[1])
            if "default" not in user.picture.path:
                os.remove(user.picture.path)
            image_name = os.path.join("profile_pics", str(user.pk) + ".jpg")
            user.picture.save(image_name, ContentFile(image_data))

        return Response(data=serializer.data, status=status.HTTP_200_OK)


class RetrieveUserPicture(APIView):
    def get(self, request):
        try:
            user_email = request.query_params['email']
            custom_user = CustomUser.objects.get(email=user_email)
            user = User.objects.get(user=custom_user)

            with open(user.picture.path, 'rb') as f:
                image_data = f.read()

            image = Image.open(user.picture.path)
            content_type = image.get_format_mimetype()

            return HttpResponse(image_data, content_type=content_type)

        except ObjectDoesNotExist as e:
            return Response(f"{e}")


class Goodworks(APIView):
    def post(self, request):
        try:
            user = getUserData(request.data.get('email'))
            role = request.GET.get('role', None)
            if role == "freelancer":
                workmatch = getFreelancerJobPost(user)
            else:
                workmatch = getOutsourcerJobPost(user)

            if not workmatch:
                raise ObjectDoesNotExist()

            workpost = workmatch.job_post
            values = [value.social_value_name for value in workpost.social_values.all()]
            job = workpost.job_types.first()
        except ObjectDoesNotExist as e:
            return Response(f"{e}")

        if role == "freelancer":
            job_context_dict = {
                'title': workpost.title,
                'job': job.user_job_name,
                'description': workpost.description,
                'hourly_rate': workpost.hourly_rate,
                'location': workpost.location.location,
                'company': workpost.outsourcer.company,
                'outsourcer': workpost.outsourcer.user.firstname + ' ' + workpost.outsourcer.user.surname,
                'outsourcer_email': workpost.outsourcer.user.user.email,
                'outsourcer_id': workpost.outsourcer.pk,
                'outsourcer_values': values,
                'user_id': user.pk,
                'job_id': workpost.pk,
            }
        else:
            freelancer_values = [value.social_value_name for value in user.values.all()]
            job_context_dict = {
                'freelancer': workmatch.freelancer.user.firstname + ' ' + workmatch.freelancer.user.surname,
                'freelancer_email': workmatch.freelancer.user.user.email,
                'timezone': str(user.timezone),
                'location': user.location.location,
                'job': job.user_job_name,
                'values': freelancer_values,
                'user_id': user.pk,
                'job_id': workpost.pk,
            }

        return Response(job_context_dict)


def getFreelancerJobPost(user):
    freelancer = Freelancer.objects.get(user=user)
    try:
        outsourcer = Outsourcer.objects.get(user=user)
        workmatch = WorkMatch.objects.exclude(outsourcer=outsourcer).filter(freelancer=freelancer, freelancer_confirmed=None).order_by('-score').first()
    except ObjectDoesNotExist:
        workmatch = WorkMatch.objects.filter(freelancer=freelancer, freelancer_confirmed=None).order_by('-score').first()

    return workmatch


def getOutsourcerJobPost(user):
    outsourcer = Outsourcer.objects.get(user=user)
    workmatch = WorkMatch.objects.filter(outsourcer=outsourcer, outsourcer_confirmed=None).order_by('-score').first()
    return workmatch


class DecideWorkMatch(APIView):
    def post(self, request):
        try:
            user_id = request.data.get('user_id')
            user = get_object_or_404(User, id=user_id)
            job_post_id = request.data.get('job_id')
            job_post = get_object_or_404(JobPost, id=job_post_id)

            action_taker = request.data.get('action_taker')
            if action_taker == 'freelancer':
                freelancer = get_object_or_404(Freelancer, user=user)
                work_match = WorkMatch.objects.filter(freelancer=freelancer, job_post=job_post,
                                                      freelancer_confirmed=None).first()
                work_match.freelancer_confirmed = request.data.get('status')
                work_match.save()
            else:
                outsourcer = get_object_or_404(Outsourcer, user=user)
                work_match = WorkMatch.objects.filter(outsourcer=outsourcer, job_post=job_post,
                                                      outsourcer_confirmed=None).first()
                work_match.outsourcer_confirmed = request.data.get('status')
                work_match.save()
            return Response(status=status.HTTP_200_OK)

        except ObjectDoesNotExist as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class GoodFriends(APIView):

    def post(self, request):
        try:
            custom_user = CustomUser.objects.get(email=request.data.get('email'))
            user = User.objects.get(user=custom_user)
            friend_match = FriendMatch.objects.filter((Q(user1=user) & Q(status_user1=None)) | (Q(user2=user) & Q(status_user2=None))).order_by("-score").first()
            if friend_match is None:
                return Response("No matches.")

            if friend_match.user2 == user:
                friend = friend_match.user1
            else:
                friend = friend_match.user2

            values = []
            for value in friend.values.all():
                values.append(value.social_value_name)

            values = ', '.join(values)
        except ObjectDoesNotExist as e:
            return Response(f"{e} does not exist")

        friend_email = CustomUser.objects.get(pk=friend.pk).email

        friend_context_dict = {
            'name': friend.firstname + ' ' + friend.surname,
            'values': values,
            'work_type': friend.work_of_interest.user_job_name,
            'location': friend.location.location,
            'timezone': str(friend.timezone),
            'friend_id': friend.pk,
            'user_id': user.pk,
            'email': friend_email,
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


class GetFreelancerAndOutsourcerIfExists(APIView):
    def post(self, request):
        custom_user = CustomUser.objects.get(email=request.data.get('email'))
        user = User.objects.get(user=custom_user)

        response = {}
        try:
            freelancer = Freelancer.objects.get(user=user)
            freelancer_dict = model_to_dict(freelancer)

            work_types = [str(job) for job in freelancer_dict['work_types']]
            work_types = '~'.join(work_types)

            skills = FreelancerSkillSet.objects.filter(freelancer=freelancer)
            skills = [str(skill) for skill in skills]
            skills = '~'.join(skills)
            freelancer_response = {'time_diff_tolerance': freelancer.time_diff_tolerance,
                                   'hourly_rate': freelancer_dict['hourly_rate'],
                                   'work_types': work_types,
                                   'skills': skills}
            
            response = {'freelancer': freelancer_response,
                        'isFreelancer': 1,}
        except Freelancer.DoesNotExist:
            response['isFreelancer'] = 0
            
        try:
            outsourcer = Outsourcer.objects.get(user=user)
            response['isOutsourcer'] = 1
            response['outsourcer'] = model_to_dict(outsourcer)
            job_posts = JobPost.objects.filter(outsourcer=outsourcer)
                
            job_post_dict = {job.id: model_to_dict(job, fields=('id', 'title', 'hourly_rate', 'description')) for job in job_posts}
            for id, job_dict in job_post_dict.items():
                job = JobPost.objects.filter(id=id)[0]
                job_dict['location'] = str(job.location)
                job_dict['time_diff_tolerance'] = str(job.time_diff_tolerance)
                job_dict['job_types'] = [str(job_type) for job_type in job.job_types.all()]
                job_dict['social_values'] = [str(soc_value) for soc_value in job.social_values.all()]
                job_dict['must_haves'] = [str(skill) for skill in OutsourcerSkillSet.objects.filter(outsourcer=outsourcer, job_post=job, required=True)]
                job_dict['could_haves'] = [str(skill) for skill in OutsourcerSkillSet.objects.filter(outsourcer=outsourcer, job_post=job, required=False)]

            response['job_posts'] = job_post_dict

        except Outsourcer.DoesNotExist:
            response['isOutsourcer'] = 0

        return Response(response, status=status.HTTP_200_OK)
    

class GetJobPost(APIView):
    def post(self, request):
        job_post = JobPost.objects.filter(id=request.data.get('job_post_id'))[0]
        outsourcer = job_post.outsourcer
        response = {}
        response['job_post'] = model_to_dict(job_post, fields=('title', 'hourly_rate', 'description'))
        response['job_post']['location'] = str(job_post.location)
        response['job_post']['time_diff_tolerance'] = str(job_post.time_diff_tolerance)
        response['job_post']['job_types'] = [str(job_type) for job_type in job_post.job_types.all()][0]
        response['job_post']['social_values'] = [str(soc_value) for soc_value in job_post.social_values.all()]
        response['job_post']['must_haves'] = [str(skill) for skill in OutsourcerSkillSet.objects.filter(job_post=job_post, required=True)]
        response['job_post']['could_haves'] = [str(skill) for skill in OutsourcerSkillSet.objects.filter(job_post=job_post, required=False)]
        response['job_post']['outsourcers_company'] = outsourcer.company
        return Response(response, status=status.HTTP_200_OK)
    

class GetAcceptedMatches(APIView):
    def post(self, request):
        type = request.data.get('type')
        user = getUserData(request.data.get('email'))
        if type == 'freelancer':
            freelancer = Freelancer.objects.filter(user=user)[0]
            matches = WorkMatch.objects.filter(Q(freelancer=freelancer) & (Q(outsourcer_confirmed='yes') | Q(outsourcer_confirmed='Yes')) & (Q(freelancer_confirmed='yes') | Q(freelancer_confirmed='Yes')))
            job_posts = [match.job_post for match in matches]
            job_post_dict = {job.id: model_to_dict(job, fields=('id', 'title', 'hourly_rate', 'description')) for job in job_posts}

            for id, job_dict in job_post_dict.items():
                job = JobPost.objects.filter(id=id)[0]
                outsourcer = job.outsourcer
                job_dict['outsourcer'] = model_to_dict(outsourcer)
                job_dict['outsourcer_email'] = job.outsourcer.user.user.email
                job_dict['location'] = str(job.location)
                job_dict['time_diff_tolerance'] = str(job.time_diff_tolerance)
                job_dict['job_types'] = [str(job_type) for job_type in job.job_types.all()]
                job_dict['social_values'] = [str(soc_value) for soc_value in job.social_values.all()]

            if (job_post_dict == {}):
                job_post_dict = 'no matches'
                
            return Response(job_post_dict, status=status.HTTP_200_OK)
        elif type == 'outsourcer':
            outsourcer = Outsourcer.objects.filter(user=user)[0]
            matches = WorkMatch.objects.filter(Q(outsourcer=outsourcer) & (Q(outsourcer_confirmed='yes') | Q(outsourcer_confirmed='Yes')) & (Q(freelancer_confirmed='yes') | Q(freelancer_confirmed='Yes')))
            response = {}
            for match in matches:
                response[match.job_post.title] = []

            outsourcer_job_posts = JobPost.objects.filter(outsourcer=outsourcer)
            for job in outsourcer_job_posts:
                for match in matches:
                    if job == match.job_post:
                        freelancer = match.freelancer

                        freelancer_dict = model_to_dict(freelancer)
                        freelancer_user = freelancer.user
                        user_dict = model_to_dict(freelancer_user)
                        freelancer_email = freelancer_user.user.email
                        candidate = {'firstname': freelancer_user.firstname,
                                     'surname': freelancer_user.surname,
                                     'location': str(freelancer_user.location),
                                     'timezone': str(freelancer_user.timezone),
                                     'time_diff_tolerance': str(freelancer.time_diff_tolerance),
                                     'email': freelancer_email,
                                     'hourly_rate': freelancer.hourly_rate,
                                     'work_types': [str(job) for job in freelancer_dict['work_types']],
                                     'values': [str(value) for value in user_dict['values']]
                                     }
                        response[match.job_post.title].append(candidate)

            if (response == {}):
                response = 'no matches'

            return Response(response, status=status.HTTP_200_OK)
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)        


class Unmatch(APIView):
    def post(self, request):
        freelancer_email = request.data.get('freelancer_email')
        outsourcer_email = request.data.get('outsourcer_email')
        job_title = request.data.get('job_title')

        freelancer_user = getUserData(freelancer_email)
        outsourcer_user = getUserData(outsourcer_email)

        freelancer = Freelancer.objects.filter(user=freelancer_user)[0]
        outsourcer = Outsourcer.objects.filter(user=outsourcer_user)[0]

        job_post = JobPost.objects.filter(outsourcer=outsourcer, title=job_title)[0]

        workmatch = WorkMatch.objects.filter(freelancer=freelancer, outsourcer=outsourcer, job_post=job_post)[0]
        workmatch.freelancer_confirmed = None
        workmatch.outsourcer_confirmed = None
        workmatch.save()
        return Response(status=status.HTTP_200_OK)
    

class GetFriendsView(APIView):
    def post(self, request):
        user = getUserData(request.data.get('email'))
        matches = FriendMatch.objects.filter((Q(user1=user) | Q(user2=user))
                                             & (Q(status_user1='yes') | Q(status_user1='Yes'))
                                             & (Q(status_user2='yes') | Q(status_user2='Yes')))
        
        response = {}
        for match in matches:
            if match.user1 == user:
                response[match.user2.firstname] = user_to_dict(match.user2)
            else:
                response[match.user1.firstname] = user_to_dict(match.user1)
        
        if (response == {}):
            response = 'no matches'
        return Response(response, status=status.HTTP_200_OK)

def user_to_dict(user):
    response = {'firstname': user.firstname,
                'surname': user.surname,
                'location': str(user.location),
                'timezone': str(user.timezone),
                'values': [str(value) for value in user.values.all()],
                'work_of_interest': str(user.work_of_interest),
                'email': user.user.email}

    return response

class Unfriend(APIView):
    def post(self, request):
        user1_email = request.data.get('email1')
        user2_email = request.data.get('email2')
        user1 = getUserData(user1_email)
        user2 = getUserData(user2_email)

        match = FriendMatch.objects.filter((Q(user1=user1) & Q(user2=user2)) | (Q(user1=user2) & Q(user2=user1)))[0]
        match.status_user1 = None
        match.status_user2 = None
        match.save()
        return Response(status=status.HTTP_200_OK)
