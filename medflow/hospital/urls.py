from django.urls import path , include
from .views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'department', DepartmentApiViewSet , basename="department")
router.register("general_history/questions" , GeneralHistoryQuestionApiViewSet ,basename= "general_history_question")

urlpatterns = [

    
]
urlpatterns += router.urls