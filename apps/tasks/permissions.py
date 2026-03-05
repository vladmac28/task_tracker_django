from rest_framework.permissions import BasePermission

class IsAdminOrOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        user = request.user
        if getattr(user, "role", None) == "admin" or getattr(user, "is_superuser", False):
            return True
        return obj.created_by_id == user.id
