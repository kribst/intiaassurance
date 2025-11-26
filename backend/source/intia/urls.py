from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("gestion.urls")),  # toutes les routes API dans l'app unique
    path("accounts/", include("django.contrib.auth.urls")),  # login/logout
    path("", include("gestion.web_urls")),  # nos vues HTML (nouveau module d'urls)
]

