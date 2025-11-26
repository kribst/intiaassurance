"""
Tests pour les vues web (Django templates).
Testent l'affichage des pages, formulaires, et redirections.
"""
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model

from ..models import Succursale, Client, Assurance
from ..factories import (
    SuccursaleFactory,
    UserFactory,
    ClientFactory,
    AssuranceFactory,
)

User = get_user_model()


class WebViewsTestCase(TestCase):
    """Classe de base pour les tests des vues web."""
    
    def setUp(self):
        """Configuration initiale."""
        self.client = Client()
        self.succursale = SuccursaleFactory()
        self.user = UserFactory(succursale=self.succursale)


class AuthenticationWebTests(WebViewsTestCase):
    """Tests d'authentification pour les vues web."""
    
    def test_login_page_accessible(self):
        """Test que la page de login est accessible sans authentification."""
        url = reverse("login")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
    
    def test_home_requires_login(self):
        """Test que la page d'accueil nécessite une authentification."""
        url = reverse("home")
        response = self.client.get(url)
        # Redirige vers la page de login
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)
    
    def test_home_accessible_when_logged_in(self):
        """Test que la page d'accueil est accessible quand connecté."""
        self.client.force_login(self.user)
        url = reverse("home")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)


class ClientWebViewsTests(WebViewsTestCase):
    """Tests pour les vues web des clients."""
    
    def test_client_list_requires_login(self):
        """Test que la liste des clients nécessite une authentification."""
        url = reverse("client_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)
    
    def test_client_list_display(self):
        """Test l'affichage de la liste des clients."""
        client1 = ClientFactory(succursale=self.succursale)
        client2 = ClientFactory(succursale=self.succursale)
        
        self.client.force_login(self.user)
        url = reverse("client_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # Vérifier que les clients sont dans le contexte
        self.assertIn(client1, response.context["object_list"])
        self.assertIn(client2, response.context["object_list"])
    
    def test_client_create_form_display(self):
        """Test l'affichage du formulaire de création."""
        self.client.force_login(self.user)
        url = reverse("client_create")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # Vérifier que le formulaire est présent
        self.assertIn("form", response.context)
    
    def test_client_create_post(self):
        """Test la création d'un client via formulaire."""
        self.client.force_login(self.user)
        url = reverse("client_create")
        data = {
            "nom": "Nouveau",
            "prenom": "Client",
            "type_client": "PARTICULIER",
            "succursale": self.succursale.id
        }
        response = self.client.post(url, data)
        # Devrait rediriger vers la liste après création
        self.assertEqual(response.status_code, 302)
        self.assertIn("clients", response.url)
        # Vérifier que le client a été créé
        self.assertTrue(Client.objects.filter(nom="Nouveau").exists())
    
    def test_client_update_form_display(self):
        """Test l'affichage du formulaire de modification."""
        client = ClientFactory(succursale=self.succursale)
        self.client.force_login(self.user)
        url = reverse("client_update", args=[client.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)
    
    def test_client_update_post(self):
        """Test la modification d'un client via formulaire."""
        client = ClientFactory(nom="Ancien", succursale=self.succursale)
        self.client.force_login(self.user)
        url = reverse("client_update", args=[client.id])
        data = {
            "nom": "Modifié",
            "prenom": client.prenom,
            "type_client": client.type_client,
            "succursale": client.succursale.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        client.refresh_from_db()
        self.assertEqual(client.nom, "Modifié")
    
    def test_client_delete_confirmation(self):
        """Test l'affichage de la confirmation de suppression."""
        client = ClientFactory(succursale=self.succursale)
        self.client.force_login(self.user)
        url = reverse("client_delete", args=[client.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # Vérifier que le client est dans le contexte
        self.assertEqual(response.context["object"], client)
    
    def test_client_delete_post(self):
        """Test la suppression d'un client."""
        client = ClientFactory(succursale=self.succursale)
        self.client.force_login(self.user)
        url = reverse("client_delete", args=[client.id])
        response = self.client.post(url)
        # Devrait rediriger vers la liste après suppression
        self.assertEqual(response.status_code, 302)
        self.assertIn("clients", response.url)
        # Vérifier que le client a été supprimé
        self.assertFalse(Client.objects.filter(id=client.id).exists())


class AssuranceWebViewsTests(WebViewsTestCase):
    """Tests pour les vues web des assurances."""
    
    def test_assurance_list_requires_login(self):
        """Test que la liste des assurances nécessite une authentification."""
        url = reverse("assurance_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)
    
    def test_assurance_list_display(self):
        """Test l'affichage de la liste des assurances."""
        client = ClientFactory(succursale=self.succursale)
        assurance1 = AssuranceFactory(client=client, succursale=self.succursale)
        assurance2 = AssuranceFactory(client=client, succursale=self.succursale)
        
        self.client.force_login(self.user)
        url = reverse("assurance_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertIn(assurance1, response.context["object_list"])
        self.assertIn(assurance2, response.context["object_list"])
    
    def test_assurance_create_form_display(self):
        """Test l'affichage du formulaire de création."""
        self.client.force_login(self.user)
        url = reverse("assurance_create")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertIn("form", response.context)
    
    def test_assurance_create_post(self):
        """Test la création d'une assurance via formulaire."""
        client = ClientFactory(succursale=self.succursale)
        self.client.force_login(self.user)
        url = reverse("assurance_create")
        data = {
            "numero_contrat": "CONTRACT-TEST",
            "type_assurance": "AUTO",
            "date_debut": "2024-01-01",
            "date_fin": "2024-12-31",
            "montant_prime": "50000.00",
            "frequence_paiement": "MENSUEL",
            "statut": "ACTIF",
            "client": client.id,
            "succursale": self.succursale.id
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302)
        self.assertIn("assurances", response.url)
        self.assertTrue(Assurance.objects.filter(numero_contrat="CONTRACT-TEST").exists())

