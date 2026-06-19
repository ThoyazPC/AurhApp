from django.urls import path
from .views import (
    RoleListCreateView,
    RoleDetailUpdateDeleteView,
    RoleAssignPermissionView,
)

urlpatterns = [
    path('', RoleListCreateView.as_view(), name='role-list-create'),
    path('<int:pk>/', RoleDetailUpdateDeleteView.as_view(), name='role-detail-update-delete'),
    path('assign-permission/', RoleAssignPermissionView.as_view(), name='assign-permission'),
]
