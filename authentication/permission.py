from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role == 'ADMIN'

class IsStaff(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role in ['ADMIN', 'STAFF']

class IsOwnerOrStaff(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user or request.user.role in ['ADMIN', 'STAFF']
