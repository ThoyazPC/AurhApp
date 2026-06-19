from django.contrib.auth import get_user_model
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from core.permissions import HasPermission
from .serializers import UserSerializer, UserUpdateSerializer, AssignRoleSerializer
from roles.models import Role, UserRole

User = get_user_model()


class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, HasPermission('user_view')]


class UserDetailUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, HasPermission('user_view')]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return UserUpdateSerializer
        return UserSerializer

    def update(self, request, *args, **kwargs):
        if not request.user.has_permission('user_update'):
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        if not request.user.has_permission('user_delete'):
            return Response({'detail': 'Permission denied.'}, status=status.HTTP_403_FORBIDDEN)
        return super().destroy(request, *args, **kwargs)


class AssignRoleView(generics.GenericAPIView):
    serializer_class = AssignRoleSerializer
    permission_classes = [IsAuthenticated, HasPermission('user_update')]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = User.objects.filter(id=serializer.validated_data['user_id']).first()
        role = Role.objects.filter(id=serializer.validated_data['role_id']).first()
        if not user or not role:
            return Response({'detail': 'User or role not found.'}, status=status.HTTP_404_NOT_FOUND)
        UserRole.objects.get_or_create(user=user, role=role)
        return Response({'message': 'Role assigned successfully.'}, status=status.HTTP_200_OK)
