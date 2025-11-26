from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Succursale, User, Client, Assurance


@admin.register(Succursale)
class SuccursaleAdmin(admin.ModelAdmin):
    list_display = ("nom", "code", "adresse", "telephone")
    search_fields = ("nom", "code")
    list_filter = ("code",)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Informations métier", {"fields": ("role", "succursale")}),
    )
    list_display = ("username", "email", "first_name", "last_name", "role", "succursale", "is_staff")
    list_filter = ("role", "succursale", "is_staff", "is_superuser")
    search_fields = ("username", "email", "first_name", "last_name")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = (
        "nom",
        "prenom",
        "type_client",
        "succursale",
        "telephone",
        "email",
        "actif",
        "date_creation",
    )
    list_filter = ("type_client", "succursale", "actif")
    search_fields = ("nom", "prenom", "telephone", "email")
    readonly_fields = ("date_creation", "date_modification")


@admin.register(Assurance)
class AssuranceAdmin(admin.ModelAdmin):
    list_display = (
        "numero_contrat",
        "client",
        "succursale",
        "type_assurance",
        "statut",
        "date_debut",
        "date_fin",
        "montant_prime",
    )
    list_filter = ("type_assurance", "statut", "succursale")
    search_fields = ("numero_contrat", "client__nom", "client__prenom")