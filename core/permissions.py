from django.apps import apps
from rest_framework.permissions import BasePermission


def HasPermission(permission_code):
    class PermissionClass(BasePermission):
        message = 'You do not have permission to perform this action.'

        def has_permission(self, request, view):
            user = getattr(request, 'user', None)
            if not user or not user.is_authenticated:
                return False

            Permission = apps.get_model('permissions', 'Permission')
            return Permission.objects.filter(
                code=permission_code,
                role_permissions__role__user_roles__user=user,
            ).exists()

    return PermissionClass
