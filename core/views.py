from rest_framework.response import Response
from rest_framework.views import APIView


class HomeView(APIView):
    permission_classes = []

    def get(self, request):
        return Response({
            'message': 'Welcome to auth_service API',
            'endpoints': {
                'register': '/api/auth/register/',
                'login': '/api/auth/login/',
                'refresh': '/api/auth/token/refresh/',
                'logout': '/api/auth/logout/',
                'profile': '/api/auth/profile/',
                'roles': '/api/roles/',
                'permissions': '/api/permissions/',
                'users': '/api/users/',
            },
        })
