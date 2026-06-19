from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from roles.models import Role
from permissions.models import Permission


class Command(BaseCommand):
    help = 'Seed default admin user, roles, and permissions.'

    def handle(self, *args, **options):
        User = get_user_model()
        permissions = [
            {'name': 'User Create', 'code': 'user_create', 'description': 'Create users'},
            {'name': 'User View', 'code': 'user_view', 'description': 'View user details'},
            {'name': 'User Update', 'code': 'user_update', 'description': 'Update users'},
            {'name': 'User Delete', 'code': 'user_delete', 'description': 'Delete users'},
            {'name': 'Role Create', 'code': 'role_create', 'description': 'Create roles'},
            {'name': 'Role View', 'code': 'role_view', 'description': 'View roles'},
            {'name': 'Role Update', 'code': 'role_update', 'description': 'Update roles'},
            {'name': 'Role Delete', 'code': 'role_delete', 'description': 'Delete roles'},
            {'name': 'Permission Create', 'code': 'permission_create', 'description': 'Create permissions'},
            {'name': 'Permission View', 'code': 'permission_view', 'description': 'View permissions'},
            {'name': 'Permission Update', 'code': 'permission_update', 'description': 'Update permissions'},
            {'name': 'Permission Delete', 'code': 'permission_delete', 'description': 'Delete permissions'},
        ]

        admin_role, _ = Role.objects.get_or_create(name='Admin', defaults={'description': 'Administrator role'})
        for permission_data in permissions:
            permission, _ = Permission.objects.get_or_create(code=permission_data['code'], defaults=permission_data)
            admin_role.permissions.add(permission)

        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
            }
        )

        if created:
            admin_user.set_password('Admin@1234')
            admin_user.save()

        from roles.models import UserRole
        UserRole.objects.get_or_create(user=admin_user, role=admin_role)

        self.stdout.write(self.style.SUCCESS('Admin user, roles and permissions seeded successfully.'))
