import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE',
                      'goodbridge.settings')

import django
django.setup()
from goodbridgeapp.models import SocialValue, User, Freelancer, Outsourcer, JobPost, UserJob, Skill, FriendMatch, Location
import datetime
import pytz


def populate():

    social_values = [
        "Climate Justice", "COVID19", "Feminism", "Food Insecurity", "Homelessness", "LGBTQIA+ Rights",
        "Mental Health", "Poverty Eradication", "Racial Justice", "Disability Right", "Refugee Crisis",
        "Reproductive Rights", "Sexual Health", "Voting Rights", "Other",
    ]

    locations = [
        "AFRICA", "ANTARCTICA", "ASIA", "EUROPE", "NORTH_AMERICA", "SOUTH_AMERICA", "OCEANIA",
    ]

    users = [
        {"firstname": "John",
         "surname": "Johnson",
         "email": "john.johnson@gmail.com",
         "location": "Europe",
         "timezone": pytz.timezone("Europe/London"),
         "time_diff_tolerance": datetime.time(3, 0, 0),
         "values": ["Sexual Health", "Mental Health"],
         "is_freelancer": True,
         "outsourcer_data": None},

        {"firstname": "Andy",
         "surname": "Anderson",
         "email": "andy.anderson@gmail.com",
         "location": "Europe",
         "timezone": pytz.timezone("Europe/Amsterdam"),
         "time_diff_tolerance": datetime.time(1, 30, 0),
         "values": ["COVID19", "Mental Health", "Voting Rights"],
         "is_freelancer": False,
         "outsourcer_data": {
             "freelancers": ["john.johnson@gmail.com", ],
             "social_values": ["Racial Justice", ]
         }},
    ]

    job_posts = [
        {"outsourcer": "andy.anderson@gmail.com",
         "title": "DEFAULT",
         "work_type": "Christmas Fair Photography",
         "location": "Asia",
         "hourly_rate": 12.50,
         "description": "The Christmas fair should be photographed on the 23th December.",
         "created_at": datetime.datetime(2022, 10, 27, 12, 0, 0, tzinfo=pytz.UTC),
         "applicants": ["Photography", ]},
    ]

    user_jobs = [
        {"user_job_name": "Photography",
         "users": ["john.johnson@gmail.com"],
         "skills": ["Landscapes", "GoPro"]},
    ]

    friend_matches = [
        {"user1": "john.johnson@gmail.com",
         "user2": "andy.anderson@gmail.com"},
    ]

    new_social_values = [add_social_value(value) for value in social_values]
    new_locations = [add_location(location) for location in locations]
    new_users = [add_user(user) for user in users]
    new_user_jobs = [add_user_job(user_job) for user_job in user_jobs]
    new_job_posts = [add_job_post(job_post) for job_post in job_posts]
    new_friend_matches = [add_friends(friend_pair) for friend_pair in friend_matches]


def add_social_value(name):
    social_value = SocialValue.objects.get_or_create(social_value_name=name)[0]

    social_value.save()
    return social_value


def add_location(name):
    location = Location.objects.get_or_create(location=name)[0]

    location.save()
    return location


def add_user(dictionary):
    location = Location.objects.get(location=dictionary["location"])
    user = User.objects.get_or_create(email=dictionary["email"], location=location)[0]
    user.firstname = dictionary["firstname"]
    user.surname = dictionary["surname"]
    user.timezone = dictionary["timezone"]
    user.time_diff_tolerance = dictionary["time_diff_tolerance"]

    for value_name in dictionary["values"]:
        value = SocialValue.objects.get(social_value_name=value_name)
        user.values.add(value)

    user.save()

    if dictionary["is_freelancer"] is True:
        add_freelancer(dictionary)
    if dictionary["outsourcer_data"] is not None:
        add_outsourcer(dictionary)

    return user


def add_freelancer(dictionary):
    corresponding_user = User.objects.get(email=dictionary["email"])
    freelancer = Freelancer.objects.get_or_create(user=corresponding_user)[0]

    freelancer.save()
    return freelancer


def add_outsourcer(dictionary):
    corresponding_user = User.objects.get(email=dictionary["email"])
    outsourcer = Outsourcer.objects.get_or_create(user=corresponding_user)[0]
    for freelancer_email in dictionary["outsourcer_data"]["freelancers"]:
        corresponding_user = User.objects.get(email=freelancer_email)
        freelancer = Freelancer.objects.get(user=corresponding_user)
        outsourcer.freelancers.add(freelancer)
    for value_name in dictionary["outsourcer_data"]["social_values"]:
        value = SocialValue.objects.get(social_value_name=value_name)
        outsourcer.social_values.add(value)

    outsourcer.save()
    return outsourcer


def add_user_job(dictionary):
    user_job = UserJob.objects.get_or_create(user_job_name=dictionary["user_job_name"])[0]
    for user_email in dictionary["users"]:
        user = User.objects.get(email=user_email)
        user_job.users.add(user)
    user_job.save()

    for skill in dictionary["skills"]:
        data_dictionary = {"skill_name": skill, "user_job": user_job}
        add_skill(data_dictionary)

    return user


def add_skill(dictionary):
    skill = Skill.objects.get_or_create(skill_name=dictionary["skill_name"], user_job=dictionary["user_job"])[0]

    skill.save()
    return skill


def add_job_post(dictionary):
    corresponding_user = User.objects.get(email=dictionary["outsourcer"])
    outsourcer = Outsourcer.objects.get(user=corresponding_user)
    location = Location.objects.get(location=dictionary["location"])

    job_post = JobPost.objects.get_or_create(outsourcer=outsourcer,
                                             title=dictionary["title"],
                                             work_type=dictionary["work_type"],
                                             location=location,
                                             hourly_rate=dictionary["hourly_rate"],
                                             description=dictionary["description"])[0]

    job_post.created_at = dictionary["created_at"]

    for applicant_name in dictionary["applicants"]:
        applicant = UserJob.objects.get(user_job_name=applicant_name)
        job_post.applicants.add(applicant)

    job_post.save()
    return job_post


def add_friends(dictionary):
    user1 = User.objects.get(email=dictionary["user1"])
    user2 = User.objects.get(email=dictionary["user2"])
    friend_pair = FriendMatch.objects.get_or_create(user1=user1, user2=user2)[0]

    friend_pair.save()
    return friend_pair


if __name__ == '__main__':
    print("Starting Goodbridge population script...")
    populate()
    print("Done")
