import datetime

import pytz
from rest_framework import serializers
from django.core import exceptions
import django.contrib.auth.password_validation as validators
from .models import User, Location, CustomUser
from django.utils import timezone


class UserAuthSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["id", "email", "password"]

    def validate(self, data):
        """
        Perform details validation
        """
        password = data.get('password')
        password2 = self.context.get('request').data.get('password2')
        user = CustomUser(**data)
        errors = []

        try:
            validators.validate_password(password=password, user=user)
        except exceptions.ValidationError as e:
            errors = list(e.messages)

        if password != password2:
            errors.append("The passwords do not match!")

        if errors:
            raise serializers.ValidationError(errors)

        return super(UserAuthSerializer, self).validate(data)

    def create(self, validated_data):
        customUser = CustomUser.objects.create_user(email=validated_data['email'])
        customUser.set_password(validated_data['password'])
        customUser.save()
        return customUser


class UserCreateSerializer(serializers.HyperlinkedModelSerializer):
    location = serializers.CharField()
    timezone = serializers.CharField()

    class Meta:
        model = User
        fields = ('firstname', 'surname', 'timezone', 'time_diff_tolerance', 'location',)

    def create(self, validated_data):
        location_data = validated_data.pop('location')
        timezone_data = validated_data.pop('timezone')
        timezone = pytz.timezone(timezone_data)
        email_data = self.context.get('request').data.get('email')
        time_diff_data = validated_data.pop('time_diff_tolerance')
        user_object = CustomUser.objects.get(email=email_data)
        location = Location.objects.get(location=location_data)
        user = User.objects.create(user=user_object, location=location, timezone=timezone, time_diff_tolerance=time_diff_data, **validated_data)
        return user


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ('location',)


class UserGetSerializer(serializers.HyperlinkedModelSerializer):
    timezone = serializers.ChoiceField(choices=pytz.all_timezones)
    location = serializers.IntegerField()

    class Meta:
        model = User
        fields = ('id', 'firstname', 'surname', 'time_diff_tolerance', 'timezone', 'location')

    def get(self, validated_data):
        id = validated_data.pop('id')
        location_id = validated_data.pop('location')
        location = Location.objects.get(id=location_id)
        user = User.objects.get(id=id)
        user.location = location

class UserUpdateSerializer(serializers.HyperlinkedModelSerializer):
    firstname = serializers.CharField()
    surname = serializers.CharField()
    location = serializers.CharField()
    timezone = serializers.CharField()

    class Meta:
        model = User
        fields = ('firstname', 'surname', 'timezone', 'location',)

    def update(self, instance, validated_data):
        
        instance.firstname = validated_data.get('firstname', instance.firstname)
        instance.surname = validated_data.get('surname', instance.surname)

        location_data = validated_data.get('location', instance.location)
        instance.location = Location.objects.get(location=location_data)

        timezone_data = validated_data.get('timezone', instance.timezone)
        instance.timezone = pytz.timezone(timezone_data)

        instance.save()
        # email_data = self.context.get('request').data.get('email')
        # user_object = CustomUser.objects.get(email=email_data)
        # user.update(firstname=)
        # user = User.objects.create(user=user_object, location=location, timezone=timezone, time_diff_tolerance=time_diff_data, **validated_data)
        return instance