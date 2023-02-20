from django.utils import timezone
from django.db import models
from timezone_field import TimeZoneField
import pytz
from django.contrib.auth.models import (
    BaseUserManager, AbstractBaseUser, PermissionsMixin
)
from django.contrib.auth.hashers import make_password
from uuid import uuid4
import os
from django.conf import settings


class CustomUserManager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        email = self.normalize_email(email)
        user = self.model(
            email=email,
            **extra_fields
        )
        user.set_password(password)
        # uses the default db to save
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(max_length=255, verbose_name='email address', unique=True)
    date_joined = models.DateTimeField(default=timezone.now())
    last_login = models.DateTimeField(null=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_userinfo_filled = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []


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

    def __str__(self):
        return self.location


class SocialValue(models.Model):
    social_value_name = models.CharField(max_length=128, unique=True)

    def __str__(self):
        return self.social_value_name


class User(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    firstname = models.CharField(max_length=128)
    surname = models.CharField(max_length=128)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    timezone = TimeZoneField(default='UTC', choices=[(tz, tz) for tz in pytz.all_timezones])
    time_diff_tolerance = models.TimeField(auto_now=False, null=True, auto_now_add=False,
                                           help_text="The allowable matching time difference")
    values = models.ManyToManyField(SocialValue)

    def __str__(self):
        return f"{self.firstname} {self.surname}"
    # Images renaming
    def path_and_rename(instance, filename):
        upload_to = 'profile_images'
        ext = filename.split('.')[-1]
        # get filename
        if instance.pk:
            filename = '{}.{}'.format(instance.pk, ext)
        else:
            # set filename as random string
            filename = '{}.{}'.format(uuid4().hex, ext)
        # return the whole path to the file
        return os.path.join(settings.MEDIA_ROOT, 'profile_pics', filename)

    picture = models.ImageField(default=os.path.join(settings.MEDIA_ROOT, 'profile_pics', 'default.jpg'), upload_to=path_and_rename)


class Freelancer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    # company = models.CharField(max_length=256)
    # hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    # cv = models.FileField(upload_to='')


class Outsourcer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, unique=True)
    social_values = models.ManyToManyField(SocialValue)


class UserJob(models.Model):
    user_job_name = models.CharField(max_length=128, unique=True)

    def __str__(self):
        return self.user_job_name


class JobPost(models.Model):
    outsourcer = models.ForeignKey(Outsourcer, on_delete=models.CASCADE)
    title = models.CharField(max_length=256, default="DEFAULT")
    work_type = models.CharField(max_length=256, help_text="Type of work")
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    roles = models.ManyToManyField(UserJob)


class Skill(models.Model):
    skill_name = models.CharField(max_length=128)
    user_job = models.ForeignKey(UserJob, on_delete=models.CASCADE)

    def __str__(self):
        return self.skill_name


class WorkMatch(models.Model):
    freelancer = models.ForeignKey(Freelancer, on_delete=models.CASCADE)
    outsourcer = models.ForeignKey(Outsourcer, on_delete=models.CASCADE)
    job_post = models.ForeignKey(JobPost, on_delete=models.CASCADE)
    status = models.BooleanField(null=True, default=None)


class SkillSet(models.Model):
    STATUSES = (
        ("FREE", 'Freelancer'),
        ("OUT", 'Outsourcer'),
    )

    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    user_status = models.CharField(max_length=20, choices=STATUSES, default='FREE')
    user_job = models.ForeignKey(UserJob, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    required = models.BooleanField(verbose_name='Required')

# Many-to-many relationships

# This is the only many-to-many relationship that had to be separated in a different table.
# All the others were implemented by adding a m-to-m field


class FriendMatch(models.Model):
    id = models.AutoField(primary_key=True)
    user1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user1')
    user2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user2')
    status_user1 = models.BooleanField(null=True, default=None)
    status_user2 = models.BooleanField(null=True, default=None)
