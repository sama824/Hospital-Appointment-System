from django.urls import path
from .views import *

urlpatterns = [
    path('register/',PatientRegistrationApiView.as_view(), name='register'),
    path('doctor/register/' ,   DoctorRegistrationApiView.as_view(), name="doctor_register"),
    path("assistant/register/" , AssistantRegistrationApiView.as_view(), name ="assistant_register")

]