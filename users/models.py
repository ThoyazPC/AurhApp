from django.apps import apps
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

    def get_roles(self):
        Role = apps.get_model('roles', 'Role')
        return Role.objects.filter(user_roles__user=self).distinct()

    def get_permissions(self):
        Permission = apps.get_model('permissions', 'Permission')
        return Permission.objects.filter(role_permissions__role__user_roles__user=self).distinct()

    def has_permission(self, code):
        return self.get_permissions().filter(code=code).exists()

    def is_admin_role(self):
        return self.get_roles().filter(name__iexact='admin').exists()
