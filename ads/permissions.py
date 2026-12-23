from rest_framework.permissions import SAFE_METHODS, BasePermission
from users.models import UserRoles


class IsOwnerOrAdmin(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        user = getattr(request, "user", None)
        return bool(user and user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        user = getattr(request, "user", None)
        if user is None or not user.is_authenticated:
            return False

        is_admin = (
            getattr(user, "role", None) == UserRoles.ADMIN
            or bool(getattr(user, "is_staff", False))
            or bool(getattr(user, "is_superuser", False))
        )
        is_owner = getattr(obj, "author", None) == user
        return is_admin or is_owner

