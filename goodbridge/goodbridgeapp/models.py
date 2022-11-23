from django.db import models
from timezone_field import TimeZoneField
import pytz

class SocialValue(models.Model):
    socialValueName = models.CharField(max_length=128)

    def __str__(self):
        return self.socialValueName

class User(models.Model):
    firstname = models.CharField(max_length=128)
    surname = models.CharField(max_length=128)
    email = models.EmailField(max_length=70, blank=True, unique=True)
    location = models.CharField(max_length=256)
    timezone = TimeZoneField(default='UTC', choices=[(tz, tz) for tz in pytz.all_timezones])
    timeDiff = models.TimeField(auto_now=False, auto_now_add=False, help_text="The allowable matching time difference")
    values = models.ManyToManyField(SocialValue)

    def __str__(self):
        return f"{self.firstname} {self.surname}"

class Freelancer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)

class Outsourcer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    freelancers = models.ManyToManyField(Freelancer)
    socialValues = models.ManyToManyField(SocialValue)

class JobPost(models.Model):
    outsourcer = models.ForeignKey(Outsourcer, on_delete=models.CASCADE)
    title = models.CharField(max_length=256, default="DEFAULT")
    work = models.CharField(max_length=256, help_text="Type of work")
    location = models.CharField(max_length=256)
    hourlyRate = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=False)
    createdAt = models.DateTimeField(auto_now_add=True)

class UserJob(models.Model):
    userJobName = models.CharField(max_length=128)
    jobPosts = models.ManyToManyField(JobPost)
    users = models.ManyToManyField(User)

    def __str__(self):
        return self.userJobName

class Skill(models.Model):
    skillName = models.CharField(max_length=128)
    userJob = models.ForeignKey(UserJob, on_delete=models.CASCADE)

    def __str__(self):
        return self.skillName

# Many-to-many relationships

# This is the only many-to-many relationship that had to be separated in a different table.
# All the others were implements by adding a m-to-m field

class FriendMatch(models.Model):
    user1 = models.OneToOneField(User, primary_key=True, on_delete=models.CASCADE, related_name='user1')
    user2 = models.OneToOneField(User, on_delete=models.CASCADE, related_name='user2')

