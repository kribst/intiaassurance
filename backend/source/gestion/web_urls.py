from django.urls import path
from . import web_views

urlpatterns = [
    # Accueil
    path("", web_views.HomeView.as_view(), name="home"),

    # Clients
    path("clients/", web_views.ClientListView.as_view(), name="client_list"),
    path("clients/nouveau/", web_views.ClientCreateView.as_view(), name="client_create"),
    path("clients/<int:pk>/modifier/", web_views.ClientUpdateView.as_view(), name="client_update"),
    path("clients/<int:pk>/supprimer/", web_views.ClientDeleteView.as_view(), name="client_delete"),

    # Assurances
    path("assurances/", web_views.AssuranceListView.as_view(), name="assurance_list"),
    path("assurances/nouveau/", web_views.AssuranceCreateView.as_view(), name="assurance_create"),
    path("assurances/<int:pk>/modifier/", web_views.AssuranceUpdateView.as_view(), name="assurance_update"),
    path("assurances/<int:pk>/supprimer/", web_views.AssuranceDeleteView.as_view(), name="assurance_delete"),
]