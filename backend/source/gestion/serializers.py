from rest_framework import serializers
from .models import Succursale, User, Client, Assurance


class SuccursaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Succursale
        fields = "__all__"


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "role", "succursale"]


class ClientSerializer(serializers.ModelSerializer):
    succursale_nom = serializers.CharField(source="succursale.nom", read_only=True)

    class Meta:
        model = Client
        fields = "__all__"


class AssuranceSerializer(serializers.ModelSerializer):
    client_nom = serializers.CharField(source="client.nom", read_only=True)
    succursale_nom = serializers.CharField(source="succursale.nom", read_only=True)

    class Meta:
        model = Assurance
        fields = "__all__"