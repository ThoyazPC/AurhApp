from django.urls import path
from .views import PermissionListCreateView, PermissionDetailUpdateDeleteView

urlpatterns = [
    path('', PermissionListCreateView.as_view(), name='permission-list-create'),
    path('<int:pk>/', PermissionDetailUpdateDeleteView.as_view(), name='permission-detail-update-delete'),
]
