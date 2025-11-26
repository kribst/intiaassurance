"""
Tests d'intégration pour les API REST.
Testent les endpoints, authentification, permissions et filtres.
"""
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from ..models import Succursale, User, Client, Assurance
from ..factories import (
    SuccursaleFactory,
    UserFactory,
    ClientFactory,
    AssuranceFactory,
)


class APITestCase(TestCase):
    """Classe de base pour les tests API."""
    
    def setUp(self):
        """Configuration initiale pour chaque test."""
        self.client = APIClient()
        self.succursale_douala = SuccursaleFactory(nom="INTIA-DOUALA", code="DOU001")
        self.succursale_yaounde = SuccursaleFactory(nom="INTIA-YAOUNDÉ", code="YAO001")
        
        # Créer des utilisateurs avec différents rôles
        self.admin = UserFactory(role="ADMIN", username="admin")
        self.agent_douala = UserFactory(
            role="AGENT",
            username="agent_douala",
            succursale=self.succursale_douala
        )
        self.agent_yaounde = UserFactory(
            role="AGENT",
            username="agent_yaounde",
            succursale=self.succursale_yaounde
        )
        self.direction = UserFactory(role="DIRECTION", username="direction", succursale=None)
    
    def authenticate_user(self, user):
        """Helper pour authentifier un utilisateur."""
        refresh = RefreshToken.for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')


class SuccursaleAPITest(APITestCase):
    """Tests pour l'API des succursales."""
    
    def test_list_succursales_authenticated(self):
        """Test que les utilisateurs authentifiés peuvent lister les succursales."""
        self.authenticate_user(self.agent_douala)
        url = reverse("succursale-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 2)
    
    def test_list_succursales_unauthenticated(self):
        """Test que les utilisateurs non authentifiés ne peuvent pas accéder."""
        url = reverse("succursale-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_create_succursale_admin(self):
        """Test qu'un admin peut créer une succursale."""
        self.authenticate_user(self.admin)
        url = reverse("succursale-list")
        data = {
            "nom": "INTIA-BAFOUSSAM",
            "code": "BAF001",
            "adresse": "789 Rue Test",
            "telephone": "+237 111 222 333"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Succursale.objects.filter(code="BAF001").count(), 1)
    
    def test_create_succursale_agent_forbidden(self):
        """Test qu'un agent ne peut pas créer une succursale."""
        self.authenticate_user(self.agent_douala)
        url = reverse("succursale-list")
        data = {
            "nom": "INTIA-BAFOUSSAM",
            "code": "BAF001"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_update_succursale_admin(self):
        """Test qu'un admin peut modifier une succursale."""
        self.authenticate_user(self.admin)
        url = reverse("succursale-detail", args=[self.succursale_douala.id])
        data = {"nom": "INTIA-DOUALA-UPDATED", "code": self.succursale_douala.code}
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.succursale_douala.refresh_from_db()
        self.assertEqual(self.succursale_douala.nom, "INTIA-DOUALA-UPDATED")
    
    def test_delete_succursale_admin(self):
        """Test qu'un admin peut supprimer une succursale."""
        self.authenticate_user(self.admin)
        url = reverse("succursale-detail", args=[self.succursale_douala.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Succursale.objects.filter(id=self.succursale_douala.id).exists())


class ClientAPITest(APITestCase):
    """Tests pour l'API des clients."""
    
    def setUp(self):
        """Configuration initiale."""
        super().setUp()
        # Créer des clients pour chaque succursale
        self.client_douala = ClientFactory(succursale=self.succursale_douala)
        self.client_yaounde = ClientFactory(succursale=self.succursale_yaounde)
    
    def test_list_clients_agent_filtered(self):
        """Test qu'un agent ne voit que les clients de sa succursale."""
        self.authenticate_user(self.agent_douala)
        url = reverse("client-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # L'agent de DOUALA ne devrait voir que les clients de DOUALA
        client_ids = [c["id"] for c in response.data]
        self.assertIn(self.client_douala.id, client_ids)
        self.assertNotIn(self.client_yaounde.id, client_ids)
    
    def test_list_clients_direction_all(self):
        """Test que la direction voit tous les clients."""
        self.authenticate_user(self.direction)
        url = reverse("client-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        client_ids = [c["id"] for c in response.data]
        self.assertIn(self.client_douala.id, client_ids)
        self.assertIn(self.client_yaounde.id, client_ids)
    
    def test_create_client_agent(self):
        """Test qu'un agent peut créer un client pour sa succursale."""
        self.authenticate_user(self.agent_douala)
        url = reverse("client-list")
        data = {
            "nom": "Nouveau",
            "prenom": "Client",
            "email": "nouveau@example.com",
            "type_client": "PARTICULIER",
            "succursale": self.succursale_douala.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Client.objects.filter(nom="Nouveau").count(), 1)
    
    def test_get_client_detail(self):
        """Test la récupération du détail d'un client."""
        self.authenticate_user(self.agent_douala)
        url = reverse("client-detail", args=[self.client_douala.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["nom"], self.client_douala.nom)
    
    def test_update_client(self):
        """Test la mise à jour d'un client."""
        self.authenticate_user(self.agent_douala)
        url = reverse("client-detail", args=[self.client_douala.id])
        data = {"nom": "Nom Modifié", "prenom": self.client_douala.prenom}
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.client_douala.refresh_from_db()
        self.assertEqual(self.client_douala.nom, "Nom Modifié")
    
    def test_delete_client(self):
        """Test la suppression d'un client."""
        self.authenticate_user(self.agent_douala)
        url = reverse("client-detail", args=[self.client_douala.id])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Client.objects.filter(id=self.client_douala.id).exists())


class AssuranceAPITest(APITestCase):
    """Tests pour l'API des assurances."""
    
    def setUp(self):
        """Configuration initiale."""
        super().setUp()
        self.client_douala = ClientFactory(succursale=self.succursale_douala)
        self.client_yaounde = ClientFactory(succursale=self.succursale_yaounde)
        self.assurance_douala = AssuranceFactory(
            client=self.client_douala,
            succursale=self.succursale_douala
        )
        self.assurance_yaounde = AssuranceFactory(
            client=self.client_yaounde,
            succursale=self.succursale_yaounde
        )
    
    def test_list_assurances_agent_filtered(self):
        """Test qu'un agent ne voit que les assurances de sa succursale."""
        self.authenticate_user(self.agent_douala)
        url = reverse("assurance-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        assurance_ids = [a["id"] for a in response.data]
        self.assertIn(self.assurance_douala.id, assurance_ids)
        self.assertNotIn(self.assurance_yaounde.id, assurance_ids)
    
    def test_create_assurance(self):
        """Test la création d'une assurance."""
        self.authenticate_user(self.agent_douala)
        url = reverse("assurance-list")
        data = {
            "numero_contrat": "CONTRACT-NEW",
            "type_assurance": "AUTO",
            "date_debut": "2024-01-01",
            "date_fin": "2024-12-31",
            "montant_prime": "50000.00",
            "frequence_paiement": "MENSUEL",
            "statut": "ACTIF",
            "client": self.client_douala.id,
            "succursale": self.succursale_douala.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Assurance.objects.filter(numero_contrat="CONTRACT-NEW").count(), 1)


class AuthenticationAPITest(APITestCase):
    """Tests pour l'API d'authentification."""
    
    def test_login_success(self):
        """Test la connexion réussie."""
        url = reverse("token_obtain_pair")
        data = {
            "username": self.agent_douala.username,
            "password": "testpass123"  # Mot de passe par défaut des factories
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
    
    def test_login_invalid_credentials(self):
        """Test la connexion avec des identifiants invalides."""
        url = reverse("token_obtain_pair")
        data = {
            "username": self.agent_douala.username,
            "password": "wrongpassword"
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_me_endpoint(self):
        """Test l'endpoint /api/auth/me/."""
        self.authenticate_user(self.agent_douala)
        url = reverse("auth_me")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], self.agent_douala.username)
        self.assertEqual(response.data["role"], "AGENT")

