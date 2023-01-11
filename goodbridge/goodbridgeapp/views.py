from django.shortcuts import render
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from .serializers import UserGetSerializer, UserCreateSerializer
from .models import User
from rest_framework.utils import encoders


@csrf_exempt
def users(request):
    if request.method == 'GET':
        # get all the tasks
        users = User.objects.all()
        # serialize the task data
        serializer = UserGetSerializer(users, context={'request': request}, many=True)
        # return a Json response
        return JsonResponse(serializer.data, safe=False)
    elif request.method == 'POST':
        # parse the incoming information
        data = JSONParser().parse(request)
        serializer = UserCreateSerializer(data=data, context={'request': request})
        # check if the sent information is okay
        if serializer.is_valid():
            # if okay, save it on the database
            serializer.save()
            # provide a Json Response with the data that was saved
            return JsonResponse(serializer.data, status=201)
            # provide a Json Response with the necessary error information
        return JsonResponse(serializer.errors, status=201)


def index(request):
    return HttpResponse("Hey there stranger!")