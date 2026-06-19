from django.urls import path
from .views import AssignRoleView, UserDetailUpdateDeleteView, UserListView

urlpatterns = [
    path('', UserListView.as_view(), name='user-list'),
    path('<int:pk>/', UserDetailUpdateDeleteView.as_view(), name='user-detail-update-delete'),
    path('assign-role/', AssignRoleView.as_view(), name='assign-role'),
]
