from django.shortcuts import render
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import *
from .permissions import *
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter
# Create your views here.

class PatientRegistrationApiView(CreateAPIView):
    serializer_class = PatientRegistrationSerializer



class DoctorRegistrationApiView(CreateAPIView):
    serializer_class = DoctorRegistrationSerializer
    permission_classes = [IsAdmIN]


class AssistantRegistrationApiView(CreateAPIView):
    serializer_class = AssistantRegistrationSerializer
    permission_classes = [IsAdmIN]


class AdminRegistrationApiView(CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [IsAdmIN]



############################################
class LogInApiView(APIView):
    def post(self, request):
        serializer = LogInSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.validated_data)


############################################
class PatientProfileApiView(RetrieveAPIView):
    serializer_class = PatientSerializer
    def get_object(self):
        return self.request.user.patient
    permission_classes = [IsAuthenticated]


class DoctorProfileApiView(RetrieveAPIView):
    serializer_class = DoctorSerializer
    def get_object(self):
        return self.request.user.doctor
    permission_classes = [IsAuthenticated] 


class AssistantProfileApiView(RetrieveAPIView):
    serializer_class = AssistantSerializer
    def get_object(self):
        return self.request.user.assistant
    permission_classes = [IsAuthenticated] 


class AdminProfileApiView(RetrieveAPIView):
    serializer_class = RegistrationSerializer
    def get_object(self):
        return self.request.user
    permission_classes = [IsAuthenticated]


#############################    

class DeleteProfileApiView(DestroyAPIView):
    def get_object(self):
        return self.request.user
    permission_classes = [IsAuthenticated , DeletePermission]


##############################
class UpdateProfileApiView(UpdateAPIView):
    permission_classes = [IsAuthenticated, UpdatePermission]

    def get_object(self):
        user = self.request.user

        if user.role == "patient":
            return user.patient
        elif user.role == "doctor":
            return user.doctor
        elif user.role == "assistant":
            return user.assistant

    def get_serializer_class(self):
        user = self.request.user

        if user.role == "patient":
            return PatientSerializer
        elif user.role == "doctor":
            return DoctorSerializer
        elif user.role == "assistant":
            return AssistantSerializer

class ChangePasswordApiView(UpdateAPIView):
    serializer_class = ChangePasswordSerializer
    def get_object(self):
        return self.request.user
    permission_classes = [IsAuthenticated]

##########################################

class PatientListApiView(ListAPIView):
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()
    filter_backends = [SearchFilter]
    search_fields = ["user__username"]
    permission_classes = [IsAuthenticated]

class DoctorListApiView(ListAPIView):
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()
    filter_backends = [SearchFilter]
    search_fields = ["user__username" , "department__name"]
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "assistant":
            return Doctor.objects.filter(assistant__user=user)
        return Doctor.objects.all()

class DoctorDetailApiView(RetrieveAPIView):
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticated]

class AssistantListApiView(ListAPIView):
    serializer_class = AssistantSerializer
    queryset = Assistant.objects.all()
    filter_backends = [SearchFilter]
    search_fields = ["user__username" , "department__name"]
    permission_classes = [IsAuthenticated]



