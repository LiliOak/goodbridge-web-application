from django.db import models
from timezone_field import TimeZoneField
import pytz

class Location(models.Model):
    AF = 'AFRICA'
    AN = 'ANTARCTICA'
    AS = 'ASIA'
    EU = 'EUROPE'
    NA = 'NORTH_AMERICA'
    SA = 'SOUTH_AMERICA'
    OC = 'OCEANIA'

    LOCATION_CHOICES = (
        (AF, 'Africa'),
        (AN, 'Antarctica'),
        (AS, 'Asia'),
        (EU, 'Europe'),
        (NA, 'North America'),
        (SA, 'South America'),
        (OC, 'Oceania')
    )

    location = models.CharField(
        max_length=15,
        choices=LOCATION_CHOICES,
        default=EU,
        unique=True
    )

class SocialValue(models.Model):
    social_value_name = models.CharField(max_length=128)

    def __str__(self):
        return self.social_value_name

class User(models.Model):
    firstname = models.CharField(max_length=128)
    surname = models.CharField(max_length=128)
    email = models.EmailField(max_length=70, blank=True, unique=True)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    timezone = TimeZoneField(default='UTC', choices=[(tz, tz) for tz in pytz.all_timezones])
    time_diff_tolerance = models.TimeField(auto_now=False, auto_now_add=False, help_text="The allowable matching time difference")
    values = models.ManyToManyField(SocialValue)

    def __str__(self):
        return f"{self.firstname} {self.surname}"

class Freelancer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    # company = models.CharField(max_length=256)
    # hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    # cv = models.FileField(upload_to='')

class Outsourcer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    freelancers = models.ManyToManyField(Freelancer)
    social_values = models.ManyToManyField(SocialValue)

class UserJob(models.Model):
    user_job_name = models.CharField(max_length=128)
    users = models.ManyToManyField(User)

    def __str__(self):
        return self.user_job_name

class JobPost(models.Model):
    outsourcer = models.ForeignKey(Outsourcer, on_delete=models.CASCADE)
    title = models.CharField(max_length=256, default="DEFAULT")
    work_type = models.CharField(max_length=256, help_text="Type of work")
    location = models.OneToOneField(Location, on_delete=models.CASCADE)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    applicants = models.ManyToManyField(UserJob)

class Skill(models.Model):
    skill_name = models.CharField(max_length=128)
    user_job = models.ForeignKey(UserJob, on_delete=models.CASCADE)

    def __str__(self):
        return self.skill_name

# Many-to-many relationships

# This is the only many-to-many relationship that had to be separated in a different table.
# All the others were implemented by adding a m-to-m field

class FriendMatch(models.Model):
    user1 = models.OneToOneField(User, primary_key=True, on_delete=models.CASCADE, related_name='user1')
    user2 = models.OneToOneField(User, on_delete=models.CASCADE, related_name='user2')
