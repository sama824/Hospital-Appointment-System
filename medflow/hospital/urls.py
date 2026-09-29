from django.urls import path , include
from .views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'department', DepartmentApiViewSet , basename="department")


urlpatterns = [

    
]
urlpatterns += router.urls