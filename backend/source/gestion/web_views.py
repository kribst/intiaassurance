from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView

from .models import Client, Assurance


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "gestion/home.html"


# ---- CLIENTS ----

class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = "gestion/client_list.html"
    context_object_name = "clients"


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    fields = ["nom", "prenom", "date_naissance", "adresse", "telephone", "email", "type_client", "succursale", "actif"]
    template_name = "gestion/client_form.html"
    success_url = reverse_lazy("client_list")


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    fields = ["nom", "prenom", "date_naissance", "adresse", "telephone", "email", "type_client", "succursale", "actif"]
    template_name = "gestion/client_form.html"
    success_url = reverse_lazy("client_list")


class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = "gestion/client_confirm_delete.html"
    success_url = reverse_lazy("client_list")


# ---- ASSURANCES ----

class AssuranceListView(LoginRequiredMixin, ListView):
    model = Assurance
    template_name = "gestion/assurance_list.html"
    context_object_name = "assurances"


class AssuranceCreateView(LoginRequiredMixin, CreateView):
    model = Assurance
    fields = [
        "numero_contrat",
        "type_assurance",
        "date_debut",
        "date_fin",
        "montant_prime",
        "frequence_paiement",
        "statut",
        "client",
        "succursale",
    ]
    template_name = "gestion/assurance_form.html"
    success_url = reverse_lazy("assurance_list")


class AssuranceUpdateView(LoginRequiredMixin, UpdateView):
    model = Assurance
    fields = [
        "numero_contrat",
        "type_assurance",
        "date_debut",
        "date_fin",
        "montant_prime",
        "frequence_paiement",
        "statut",
        "client",
        "succursale",
    ]
    template_name = "gestion/assurance_form.html"
    success_url = reverse_lazy("assurance_list")


class AssuranceDeleteView(LoginRequiredMixin, DeleteView):
    model = Assurance
    template_name = "gestion/assurance_confirm_delete.html"
    success_url = reverse_lazy("assurance_list")