from django.shortcuts import render
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import CreateAPIView

# Create your views here.

class PatientRegistrationApiView(CreateAPIView):
    serializer_class = PatientRegistrationSerializer


class DoctorRegistrationApiView(CreateAPIView):
    serializer_class = DoctorRegistrationSerializer

class AssistantRegistrationApiView(CreateAPIView):
    serializer_class = AssistantRegistrationSerializer


     


