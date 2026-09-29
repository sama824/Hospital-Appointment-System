from django.shortcuts import render
from .serializers import*
from rest_framework.viewsets import ModelViewSet
from .permissions import *


# Create your views here.


class DepartmentApiViewSet (ModelViewSet):
    queryset= Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAdminOrReadOnly]
