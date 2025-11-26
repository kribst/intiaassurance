from django.contrib.auth.models import AbstractUser
from django.db import models


class Succursale(models.Model):
    nom = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    adresse = models.CharField(max_length=255, blank=True)
    telephone = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return f"{self.nom} ({self.code})"


class User(AbstractUser):
    ROLE_CHOICES = [
        ("ADMIN", "Administrateur"),
        ("AGENT", "Agent"),
        ("DIRECTION", "Direction générale"),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="AGENT")
    succursale = models.ForeignKey(
        Succursale,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="utilisateurs",
        help_text="Succursale d'affectation (null pour la Direction générale).",
    )

    def __str__(self):
        return f"{self.username} ({self.role})"


class Client(models.Model):
    TYPE_CLIENT_CHOICES = [
        ("PARTICULIER", "Particulier"),
        ("ENTREPRISE", "Entreprise"),
    ]

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100, blank=True)
    date_naissance = models.DateField(null=True, blank=True)

    adresse = models.CharField(max_length=255, blank=True)
    telephone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)

    type_client = models.CharField(max_length=20, choices=TYPE_CLIENT_CHOICES)
    succursale = models.ForeignKey(
        Succursale,
        on_delete=models.PROTECT,
        related_name="clients",
        help_text="Succursale à laquelle le client est rattaché.",
    )

    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    def __str__(self):
        full_name = f"{self.nom} {self.prenom}".strip()
        return full_name or f"Client #{self.id}"


class Assurance(models.Model):
    TYPE_ASSURANCE_CHOICES = [
        ("AUTO", "Auto"),
        ("SANTE", "Santé"),
        ("HABITATION", "Habitation"),
        ("AUTRE", "Autre"),
    ]

    STATUT_CHOICES = [
        ("ACTIF", "Actif"),
        ("EXPIRE", "Expiré"),
        ("RESILIE", "Résilié"),
        ("EN_ATTENTE", "En attente"),
    ]

    numero_contrat = models.CharField(max_length=50, unique=True)
    type_assurance = models.CharField(max_length=20, choices=TYPE_ASSURANCE_CHOICES)
    date_debut = models.DateField()
    date_fin = models.DateField()
    montant_prime = models.DecimalField(max_digits=12, decimal_places=2)
    frequence_paiement = models.CharField(max_length=50, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default="ACTIF")

    client = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name="assurances"
    )
    succursale = models.ForeignKey(
        Succursale, on_delete=models.PROTECT, related_name="assurances"
    )

    def __str__(self):
        return f"{self.numero_contrat} - {self.client}"