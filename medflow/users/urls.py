from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/',PatientRegistrationApiView.as_view(), name='register'),
    path('doctor/register/' , DoctorRegistrationApiView.as_view(), name="doctor_register"),
    path("assistant/register/" , AssistantRegistrationApiView.as_view(), name ="assistant_register"),
    path("login/",LogInApiView.as_view(),name="login"),
    path("token/refresh/",TokenRefreshView.as_view() , name="token_refresh"),
    path("profile/",PatientProfileApiView.as_view(), name="profile"),
    path("doctor/profile/",DoctorProfileApiView.as_view(), name="doctor_profile"),
    path("assistant/profile/",AssistantProfileApiView.as_view(), name="assistant_profile"),
    path("admin/profile/",AdminProfileApiView.as_view(), name="admin_profile"),
    path("delete/profile/",DeleteProfileApiView.as_view(), name="delete_profile"),
    path("admin/register/",AdminRegistrationApiView.as_view(), name="admin_register"),
    path("update/profile/",UpdateProfileApiView.as_view(), name="update_profile"),
    path("change/password/",ChangePasswordApiView.as_view(), name="change_password"),
    path("patients/",PatientListApiView.as_view(), name="patient_list"),
    path("doctors/",DoctorListApiView.as_view(), name="doctor_list"),
    path("doctors/<int:pk>/",DoctorDetailApiView.as_view(), name="doctor_detail"),
    path("assistants/",AssistantListApiView.as_view(), name="assistant_list"),
]