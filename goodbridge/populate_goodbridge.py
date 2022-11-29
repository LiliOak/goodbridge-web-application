import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE',
                      'goodbridge.settings')

import django
django.setup()
from goodbridgeapp.models import SocialValue, User, Freelancer, Outsourcer, JobPost, UserJob, Skill, FriendMatch
from datetime import datetime, timedelta
from pytz import timezone
import pytz

def populate():
    date_format = "%Y-%m-%d %H:%M:%S %Z%z"

    social_values = [
        "Climate Justice", "COVID19", "Feminism", "Food Insecurity", "Homelessness", "LGBTQIA+ Rights",
        "Mental Health", "Poverty Eradication", "Racial Justice", "Disability Right", "Refugee Crisis",
        "Reproductive Rights", "Sexual Heath", "Voting Rights", "Other",
    ]

    users = [
        {"firstname": "John",
         "surname": "Johnson",
         "email": "john.johnson@gmail.com",
         "location": "Europe",
         "timezone": timezone("Europe/London"),
         "time_diff": datetime.time(3, 0, 0),
         "values": ["Sexual Health", "Mental Health"]},

        {"firstname": "Andy",
         "surname": "Anderson",
         "email": "andy.anderson@gmail.com",
         "location": "Europe",
         "timezone": timezone("Europe/Amsterdam"),
         "time_diff": datetime.time(1, 30, 0),
         "values": ["COVID19", "Mental Health", "Voting Rights"]},
    ]

    freelancers = [
        "john.johnson@gmail.com",
    ]

    outsourcers = [
        "andy.anderson@gmail.com",
    ]

    job_posts = [
        {"outsourcer": "andy.anderson@gmail.com",
         "title": "DEFAULT",
         "work": "Christmas Fair Photography",
         "location": "Europe",
         "hourly_rate": 12.50,
         "description": "The Christmas fair should be photographed on the 23th December.",
         "created_at": datetime(2022, 10, 27, 12, 0, 0, tzinfo=pytz.utc).strftime(date_format)},
    ]

    user_jobs = [
        {"user_job_name": "Event Photographer",
         "job_posts": [], # Should add CHRISTMAS FAIR PHOTOGRAPHY's foreign key, does not exist yet
         "users": ["john.johnson@gmail.com"]},
    ]

    skills = [
        {"skill_name": "Photography",
         "user_job": ""}, # Should add EVENT PHOTOGRAPHER's foreign key, does ont exist yet
    ]

    friend_matches = [
        {"user1": "john.johnson@gmail.com",
         "user2": "andy.anderson@gmail.com"},
    ]