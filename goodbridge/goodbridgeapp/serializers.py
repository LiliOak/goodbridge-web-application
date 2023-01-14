import pytz
from rest_framework import serializers
from .models import User, Location, CustomUser
from django.utils import timezone


class UserAuthSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ["id", "email", "password"]

    def create(self, validated_data):
        customUser = CustomUser.objects.create_user(email=validated_data['email'])
        customUser.set_password(validated_data['password'])
        customUser.save()
        return customUser


class UserCreateSerializer(serializers.HyperlinkedModelSerializer):
    location = serializers.CharField()

    class Meta:
        model = User
        fields = ('id', 'firstname', 'surname', 'email', 'time_diff_tolerance', 'location',)

    def create(self, validated_data):
        location_data = validated_data.pop('location')
        location = Location.objects.get(location=location_data)
        user = User.objects.create(location=location, **validated_data)
        return user


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ('location',)


class UserGetSerializer(serializers.HyperlinkedModelSerializer):
    timezone = serializers.ChoiceField(choices=pytz.all_timezones)
    location = LocationSerializer()

    class Meta:
        model = User
        fields = ('id', 'firstname', 'surname', 'email', 'time_diff_tolerance', 'timezone', 'location')

