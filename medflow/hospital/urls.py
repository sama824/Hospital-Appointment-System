from django.urls import path , include
from .views import *
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'department', DepartmentApiViewSet , basename="department")
router.register(r"general_history/questions" , GeneralHistoryQuestionApiViewSet ,basename= "general_history_question")
router.register(r"general_history/answer" , GeneralHistoryAnswerApiViewSet , basename= "general_history_answer")
router.register(r"medical_history" , MedicalHistoryApiViewSet , basename= "medical_history")
router.register(r"entries" ,HistoryEntryApiViewSet , basename= "entries")
router.register(r"appointments" , AppointmentApiViewSet , basename= "appointments")

urlpatterns = [

    
]
urlpatterns += router.urls 
