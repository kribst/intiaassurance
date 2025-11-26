from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Succursale, User, Client, Assurance
from .serializers import (
    SuccursaleSerializer,
    UserSerializer,
    ClientSerializer,
    AssuranceSerializer,
)


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user.is_authenticated
        return request.user.is_authenticated and getattr(request.user, "role", "") == "ADMIN"


class SuccursaleViewSet(viewsets.ModelViewSet):
    queryset = Succursale.objects.all()
    serializer_class = SuccursaleSerializer
    permission_classes = [IsAdminOrReadOnly]


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminOrReadOnly]


class ClientViewSet(viewsets.ModelViewSet):
    serializer_class = ClientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = Client.objects.all()
        if getattr(user, "role", "") == "AGENT" and user.succursale_id:
            qs = qs.filter(succursale=user.succursale)
        return qs


class AssuranceViewSet(viewsets.ModelViewSet):
    serializer_class = AssuranceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = Assurance.objects.all()
        if getattr(user, "role", "") == "AGENT" and user.succursale_id:
            qs = qs.filter(succursale=user.succursale)
        return qs


class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)