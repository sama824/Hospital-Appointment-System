from rest_framework.permissions import BasePermission

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method == "GET":
            return request.user.is_authenticated
        return request.user.is_authenticated and request.user.role == "admin"



class MedicalHistoryPermission (BasePermission) :
    def has_permission(self, request, view):
        if request.method == "GET":
            return request.user.is_authenticated
        elif request.method in ["POST" , "PUT" , "PATCH"]:
             return request.user.is_authenticated and request.user.role == "doctor"
        else:
            return request.user.is_authenticated and request.user.role == "admin"

class AppointmentPermission (BasePermission) :
    def has_permission(self , request , view):
        if request.method =='POST':
            return request.user.is_authenticated and request.user.role == 'patient'
        elif request.method in ['GET' , 'PUT', 'PATCH']:
            return request.user.is_authenticated and request.user.role in ['patient' , 'assistant','admin']
        else:
            return request.user.is_authenticated and request.user.role == 'admin'
    def has_object_permission(self , request , view , obj):
        if request.method in ['GET' , 'PUT', 'PATCH']:
            return request.user.is_authenticated and (request.user.role in ['admin', 'assistant' ]or obj.patient.user == request.user )
        else:
            return request.user.is_authenticated and request.user.role == 'admin'
        