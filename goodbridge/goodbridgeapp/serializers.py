import pytz
from rest_framework import serializers
from .models import User, Location


class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = ('location',)


class UserSerializer(serializers.HyperlinkedModelSerializer):
    timezone = serializers.ChoiceField(choices=pytz.all_timezones)
    location = LocationSerializer()

    class Meta:
        model = User
        fields = ('id', 'firstname', 'surname', 'email', 'time_diff_tolerance', 'timezone', 'location')
