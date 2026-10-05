from rest_framework.permissions import BasePermission


class IsAdmIN(BasePermission):
    def has_permission(self, request, view):
        return  request.user.is_authenticated and request.user.role == 'admin'


class DeletePermission(BasePermission):
    def has_object_permission(self, request, view, obj):

        return obj == request.user  or request.user.role == 'admin'

class UpdatePermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user  or request.user.role == 'admin'