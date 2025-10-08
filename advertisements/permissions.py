
from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        print(request.user, obj.user)
        if request.method in SAFE_METHODS:
            return True
        return request.user == obj.user