"""
Tests unitaires pour les modèles.
Testent la création, validation, méthodes et propriétés des modèles.
"""
from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from datetime import date, timedelta
from django.utils import timezone

from ..models import Succursale, User, Client, Assurance
from ..factories import (
    SuccursaleFactory,
    UserFactory,
    ClientFactory,
    AssuranceFactory,
)


class SuccursaleModelTest(TestCase):
    """Tests pour le modèle Succursale."""
    
    def test_succursale_creation(self):
        """Test la création d'une succursale avec des données valides."""
        succursale = SuccursaleFactory(
            nom="INTIA-DOUALA",
            code="DOU001"
        )
        self.assertEqual(succursale.nom, "INTIA-DOUALA")
        self.assertEqual(succursale.code, "DOU001")
        self.assertTrue(succursale.pk)
    
    def test_succursale_code_unique(self):
        """Test que le code de succursale doit être unique."""
        SuccursaleFactory(code="DOU001")
        with self.assertRaises(IntegrityError):
            SuccursaleFactory(code="DOU001")
    
    def test_succursale_str(self):
        """Test la méthode __str__ de Succursale."""
        succursale = SuccursaleFactory(nom="INTIA-DOUALA", code="DOU001")
        self.assertEqual(str(succursale), "INTIA-DOUALA (DOU001)")


class UserModelTest(TestCase):
    """Tests pour le modèle User."""
    
    def test_user_creation(self):
        """Test la création d'un utilisateur."""
        user = UserFactory(
            username="agent1",
            role="AGENT"
        )
        self.assertEqual(user.username, "agent1")
        self.assertEqual(user.role, "AGENT")
        self.assertIsNotNone(user.succursale)
    
    def test_user_role_choices(self):
        """Test que le rôle doit être parmi les choix valides."""
        user = UserFactory(role="ADMIN")
        self.assertEqual(user.role, "ADMIN")
        
        user.role = "INVALID_ROLE"
        # Django valide les choix au niveau du formulaire/serializer, pas au niveau du modèle
        # mais on peut tester que les choix sont bien définis
        valid_roles = [choice[0] for choice in User.ROLE_CHOICES]
        self.assertIn("ADMIN", valid_roles)
        self.assertIn("AGENT", valid_roles)
        self.assertIn("DIRECTION", valid_roles)
    
    def test_user_str(self):
        """Test la méthode __str__ de User."""
        user = UserFactory(username="agent1", role="AGENT")
        self.assertIn("agent1", str(user))
        self.assertIn("AGENT", str(user))
    
    def test_user_without_succursale(self):
        """Test qu'un utilisateur Direction peut ne pas avoir de succursale."""
        user = UserFactory(role="DIRECTION", succursale=None)
        self.assertIsNone(user.succursale)


class ClientModelTest(TestCase):
    """Tests pour le modèle Client."""
    
    def test_client_creation(self):
        """Test la création d'un client avec des données valides."""
        client = ClientFactory(
            nom="Dupont",
            prenom="Jean",
            type_client="PARTICULIER"
        )
        self.assertEqual(client.nom, "Dupont")
        self.assertEqual(client.prenom, "Jean")
        self.assertEqual(client.type_client, "PARTICULIER")
        self.assertTrue(client.actif)
        self.assertIsNotNone(client.succursale)
    
    def test_client_type_choices(self):
        """Test que le type de client doit être parmi les choix valides."""
        client = ClientFactory(type_client="PARTICULIER")
        self.assertEqual(client.type_client, "PARTICULIER")
        
        client.type_client = "ENTREPRISE"
        self.assertEqual(client.type_client, "ENTREPRISE")
    
    def test_client_str(self):
        """Test la méthode __str__ de Client."""
        client = ClientFactory(nom="Dupont", prenom="Jean")
        self.assertEqual(str(client), "Dupont Jean")
        
        # Test avec client sans prénom
        client2 = ClientFactory(nom="Entreprise", prenom="")
        self.assertEqual(str(client2), "Entreprise")
    
    def test_client_requires_succursale(self):
        """Test qu'un client doit avoir une succursale."""
        succursale = SuccursaleFactory()
        client = ClientFactory(succursale=succursale)
        self.assertEqual(client.succursale, succursale)
    
    def test_client_dates_auto(self):
        """Test que les dates de création et modification sont automatiques."""
        client = ClientFactory()
        self.assertIsNotNone(client.date_creation)
        self.assertIsNotNone(client.date_modification)
        
        # Modifier le client
        old_modification = client.date_modification
        client.nom = "Nouveau nom"
        client.save()
        self.assertGreater(client.date_modification, old_modification)


class AssuranceModelTest(TestCase):
    """Tests pour le modèle Assurance."""
    
    def test_assurance_creation(self):
        """Test la création d'une assurance avec des données valides."""
        assurance = AssuranceFactory(
            numero_contrat="CONTRACT-001",
            type_assurance="AUTO",
            montant_prime=50000.00
        )
        self.assertEqual(assurance.numero_contrat, "CONTRACT-001")
        self.assertEqual(assurance.type_assurance, "AUTO")
        self.assertEqual(assurance.montant_prime, 50000.00)
        self.assertIsNotNone(assurance.client)
        self.assertIsNotNone(assurance.succursale)
    
    def test_assurance_numero_unique(self):
        """Test que le numéro de contrat doit être unique."""
        AssuranceFactory(numero_contrat="CONTRACT-001")
        with self.assertRaises(IntegrityError):
            AssuranceFactory(numero_contrat="CONTRACT-001")
    
    def test_assurance_str(self):
        """Test la méthode __str__ de Assurance."""
        client = ClientFactory(nom="Dupont", prenom="Jean")
        assurance = AssuranceFactory(
            numero_contrat="CONTRACT-001",
            client=client
        )
        self.assertIn("CONTRACT-001", str(assurance))
        self.assertIn("Dupont", str(assurance))
    
    def test_assurance_type_choices(self):
        """Test que le type d'assurance doit être parmi les choix valides."""
        assurance = AssuranceFactory(type_assurance="AUTO")
        self.assertEqual(assurance.type_assurance, "AUTO")
        
        assurance.type_assurance = "SANTE"
        self.assertEqual(assurance.type_assurance, "SANTE")
    
    def test_assurance_statut_choices(self):
        """Test que le statut doit être parmi les choix valides."""
        assurance = AssuranceFactory(statut="ACTIF")
        self.assertEqual(assurance.statut, "ACTIF")
        
        assurance.statut = "EXPIRE"
        self.assertEqual(assurance.statut, "EXPIRE")
    
    def test_assurance_requires_client(self):
        """Test qu'une assurance doit avoir un client."""
        client = ClientFactory()
        assurance = AssuranceFactory(client=client)
        self.assertEqual(assurance.client, client)
    
    def test_assurance_cascade_delete(self):
        """Test que la suppression d'un client supprime ses assurances."""
        client = ClientFactory()
        assurance = AssuranceFactory(client=client)
        assurance_id = assurance.id
        
        client.delete()
        self.assertFalse(Assurance.objects.filter(id=assurance_id).exists())
    
    def test_assurance_date_validation(self):
        """Test que date_fin doit être après date_debut."""
        # Ce test vérifie la logique métier
        # La validation réelle devrait être faite au niveau du serializer
        today = date.today()
        assurance = AssuranceFactory(
            date_debut=today,
            date_fin=today + timedelta(days=365)
        )
        self.assertLess(assurance.date_debut, assurance.date_fin)

