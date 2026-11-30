from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from users.models import Patient
from .serializers import*
from rest_framework.viewsets import ModelViewSet
from .permissions import *
from rest_framework.filters import SearchFilter
from rest_framework.exceptions import PermissionDenied

# Create your views here.


class DepartmentApiViewSet (ModelViewSet):
    queryset= Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAdminOrReadOnly]

    filter_backends = [SearchFilter]
    search_fields = ["name"]


class GeneralHistoryQuestionApiViewSet (ModelViewSet):
    queryset = GeneralHistoryQuestion.objects.all()
    serializer_class = GeneralHistoryQuestionSerializer
    permission_classes = [IsAdminOrReadOnly]



class  GeneralHistoryAnswerApiViewSet (ModelViewSet):
    queryset =  GeneralHistoryAnswer.objects.all()
    serializer_class = GeneralHistoryAnswerSerializer
    permission_classes = [IsAuthenticated] 


class MedicalHistoryApiViewSet (ModelViewSet) :
    queryset = MedicalHistory.objects.all()
    serializer_class= MedicalHistorySerializer
    permission_classes = [MedicalHistoryPermission]

    filter_backends = [ SearchFilter]
    search_fields = ["title"]

    def get_queryset(self):
        user = self.request.user
        if user.role == "patient":
            return MedicalHistory.objects.filter(patient__user=user)
    

        elif user.role == "doctor":
            patient_id = self.request.query_params.get("patient_id")

            return MedicalHistory.objects.filter(
            patient_id=patient_id
        )
        return MedicalHistory.objects.all()


class HistoryEntryApiViewSet (ModelViewSet) :
    queryset = HistoryEntry.objects.all ()
    serializer_class = HistoryEntrySerializer
    permission_classes =[MedicalHistoryPermission]

    filter_backends = [ SearchFilter]
    search_fields = ["date"]

    def get_queryset(self):
            user = self.request.user
            if user.role == "patient":
                return HistoryEntry.objects.filter(medical_history__patient__user=user)


            elif user.role == "doctor":
                patient_id = self.request.query_params.get("patient_id")
                return HistoryEntry.objects.filter(
                    medical_history__patient_id=patient_id
                )


class AppointmentApiViewSet (ModelViewSet) :
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [AppointmentPermission]

    filter_backends = [SearchFilter]
    search_fields = ["date" , "time"]

    def perform_create(self, serializer):
        patient= Patient.objects.get(user=self.request.user)
        doctor= serializer.validated_data["doctor"]
        date= serializer.validated_data["date"]
        if Appointment.objects.filter(patient=patient, doctor=doctor, date=date).exclude(status="cancelled").exists():
            raise serializers.ValidationError("You already have an appointment with this doctor on this date.")
        queue_number = Appointment.objects.filter(doctor=doctor, date=date).exclude(status="cancelled").count() + 1
        serializer.save(queue_number=queue_number)
                                    

    def get_queryset(self):
        user = self.request.user
        if user.role == "patient":
            return Appointment.objects.filter(patient__user=user)
        elif user.role == "assistant":
            return Appointment.objects.filter(doctor__assistant__user=user)
        elif user.role == 'admin':
            return Appointment.objects.all()
        else:
            raise PermissionDenied('You do not have permission to view this resource.')