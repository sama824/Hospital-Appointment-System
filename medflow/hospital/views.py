from django.shortcuts import render
from .serializers import*
from rest_framework.viewsets import ModelViewSet
from .permissions import *
from rest_framework.filters import SearchFilter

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
    pagination_class = [IsAdminOrReadOnly]



class  GeneralHistoryAnswerApiViewSet (ModelViewSet):
    queryset =  GeneralHistoryAnswer.objects.all()
    serializer_class = GeneralHistoryAnswerSerializer
    permission_classes = [IsAdminOrReadOnly] 


class MedicalHistoryApiViewSet (ModelViewSet) :
    queryset = MedicalHistory.objects.all()
    serializer_class= MedicalHistorySerializer
    permission_classes = [MedicalHistoryPermission]

    filter_backends = [ SearchFilter]
    search_fields = ["title"]


class HistoryEntryApiViewSet (ModelViewSet) :
    queryset = HistoryEntry.objects.all ()
    serializer_class = HistoryEntrySerializer
    permission_classes =[MedicalHistoryPermission]
    

