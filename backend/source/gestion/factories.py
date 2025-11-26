"""
Factories pour créer des données de test facilement.
Utilise factory_boy pour générer des instances de modèles avec des données réalistes.
"""
import factory
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from .models import Succursale, Client, Assurance

User = get_user_model()


class SuccursaleFactory(factory.django.DjangoModelFactory):
    """Factory pour créer des succursales de test."""
    
    class Meta:
        model = Succursale
    
    nom = factory.Sequence(lambda n: f"Succursale {n}")
    code = factory.Sequence(lambda n: f"SUC{n:03d}")
    adresse = factory.Faker("address", locale="fr_FR")
    telephone = factory.Faker("phone_number", locale="fr_FR")


class UserFactory(factory.django.DjangoModelFactory):
    """Factory pour créer des utilisateurs de test."""
    
    class Meta:
        model = User
    
    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")
    first_name = factory.Faker("first_name", locale="fr_FR")
    last_name = factory.Faker("last_name", locale="fr_FR")
    role = "AGENT"
    succursale = factory.SubFactory(SuccursaleFactory)
    
    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        if not create:
            return
        password = extracted or "testpass123"
        self.set_password(password)
        self.save()


class ClientFactory(factory.django.DjangoModelFactory):
    """Factory pour créer des clients de test."""
    
    class Meta:
        model = Client
    
    nom = factory.Faker("last_name", locale="fr_FR")
    prenom = factory.Faker("first_name", locale="fr_FR")
    date_naissance = factory.Faker("date_of_birth", minimum_age=18, maximum_age=80)
    adresse = factory.Faker("address", locale="fr_FR")
    telephone = factory.Faker("phone_number", locale="fr_FR")
    email = factory.Faker("email", locale="fr_FR")
    type_client = "PARTICULIER"
    succursale = factory.SubFactory(SuccursaleFactory)
    actif = True


class AssuranceFactory(factory.django.DjangoModelFactory):
    """Factory pour créer des assurances de test."""
    
    class Meta:
        model = Assurance
    
    numero_contrat = factory.Sequence(lambda n: f"CONTRACT-{n:06d}")
    type_assurance = "AUTO"
    date_debut = factory.LazyFunction(lambda: timezone.now().date())
    date_fin = factory.LazyFunction(
        lambda: timezone.now().date() + timedelta(days=365)
    )
    montant_prime = factory.Faker("pydecimal", left_digits=5, right_digits=2, positive=True)
    frequence_paiement = "MENSUEL"
    statut = "ACTIF"
    client = factory.SubFactory(ClientFactory)
    succursale = factory.LazyAttribute(lambda obj: obj.client.succursale)

