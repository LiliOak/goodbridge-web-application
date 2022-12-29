from django.shortcuts import render
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from .serializers import UserSerializer
from .models import User
from rest_framework.utils import encoders

import datetime

class JSONEncoder(encoders.JSONEncoder):

    def default(self, obj):
        if isinstance(obj, datetime.tzinfo):
            return str(obj)
        return super(JSONEncoder, self).default(obj)


@csrf_exempt
def users(request):
    if request.method == 'GET':
        # get all the tasks
        users = User.objects.all()
        # serialize the task data
        serializer = UserSerializer(users, context={'request': request}, many=True)
        # return a Json response
        return JsonResponse(serializer.data, safe=False)
    elif request.method == 'POST':
        # parse the incoming information
        data = JSONParser().parse(request)
        # instanciate with the serializer
        serializer = UserSerializer(context={'request': request}, data=data, default=default_serializer)
        # check if the sent information is okay
        if serializer.is_valid():
            # if okay, save it on the database
            serializer.save()
            # provide a Json Response with the data that was saved
            return JsonResponse(serializer.data, status=201)
            # provide a Json Response with the necessary error information
        return JsonResponse(serializer.errors, status=400)


def index(request):
    return HttpResponse("Hey there stranger!")