from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    add_fieldsets = DjangoUserAdmin.add_fieldsets
    list_display = ('username', 'email', 'is_staff', 'is_active')
    search_fields = ('username', 'email')
