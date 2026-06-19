from rest_framework import serializers
from .models import Role
from permissions.models import Permission


class RoleSerializer(serializers.ModelSerializer):
    permissions = serializers.PrimaryKeyRelatedField(queryset=Permission.objects.all(), many=True, required=False)

    class Meta:
        model = Role
        fields = ('id', 'name', 'description', 'permissions', 'created_at')
        read_only_fields = ('created_at',)

    def create(self, validated_data):
        permissions = validated_data.pop('permissions', [])
        role = Role.objects.create(**validated_data)
        role.permissions.set(permissions)
        return role

    def update(self, instance, validated_data):
        permissions = validated_data.pop('permissions', None)
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.save()
        if permissions is not None:
            instance.permissions.set(permissions)
        return instance


class AssignPermissionSerializer(serializers.Serializer):
    role_id = serializers.IntegerField()
    permission_id = serializers.IntegerField()
