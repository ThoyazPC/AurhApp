from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from core.permissions import HasPermission
from .models import Role
from .serializers import RoleSerializer, AssignPermissionSerializer
from permissions.models import Permission


class RoleListCreateView(generics.ListCreateAPIView):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, HasPermission('role_view')]

    def post(self, request, *args, **kwargs):
        if not request.user.has_permission('role_create'):
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        return super().post(request, *args, **kwargs)


class RoleDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Role.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, HasPermission('role_view')]

    def update(self, request, *args, **kwargs):
        if not request.user.has_permission('role_update'):
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if not request.user.has_permission('role_delete'):
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)


class RoleAssignPermissionView(generics.GenericAPIView):
    serializer_class = AssignPermissionSerializer
    permission_classes = [IsAuthenticated, HasPermission('role_update')]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        role = Role.objects.filter(id=serializer.validated_data['role_id']).first()
        permission = Permission.objects.filter(id=serializer.validated_data['permission_id']).first()
        if not role or not permission:
            return Response({'detail': 'Role or permission not found.'}, status=status.HTTP_404_NOT_FOUND)
        role.permissions.add(permission)
        return Response({'message': 'Permission assigned to role successfully.'}, status=status.HTTP_200_OK)
