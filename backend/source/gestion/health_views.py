"""
Vues pour le health check et le monitoring de l'application.
Ces endpoints permettent de vérifier que l'application est opérationnelle.
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection
from django.core.cache import cache
from django.conf import settings
import time
import os

# psutil est optionnel pour la vérification du disque
try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False


class HealthCheckView(APIView):
    """
    Endpoint de health check basique.
    Vérifie que l'application répond correctement.
    
    GET /api/health/
    """
    permission_classes = []  # Pas d'authentification requise
    authentication_classes = []  # Pas d'authentification requise
    
    def get(self, request):
        """Retourne le statut de santé de l'application."""
        return Response({
            "status": "healthy",
            "service": "INTIA ASSURANCE API",
            "timestamp": time.time(),
            "version": "1.0.0"
        }, status=status.HTTP_200_OK)


class HealthCheckDBView(APIView):
    """
    Endpoint de health check pour la base de données.
    Vérifie que la connexion à la base de données fonctionne.
    
    GET /api/health/db/
    """
    permission_classes = []
    authentication_classes = []
    
    def get(self, request):
        """Vérifie la connexion à la base de données."""
        health_status = {
            "status": "healthy",
            "timestamp": time.time(),
            "database": {}
        }
        
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                if result:
                    health_status["database"]["status"] = "ok"
                    health_status["database"]["message"] = "Database connection successful"
                else:
                    health_status["status"] = "unhealthy"
                    health_status["database"]["status"] = "error"
                    health_status["database"]["message"] = "Database query returned no result"
        except Exception as e:
            health_status["status"] = "unhealthy"
            health_status["database"]["status"] = "error"
            health_status["database"]["message"] = str(e)
        
        http_status = (
            status.HTTP_200_OK 
            if health_status["status"] == "healthy" 
            else status.HTTP_503_SERVICE_UNAVAILABLE
        )
        
        return Response(health_status, status=http_status)


class HealthCheckCacheView(APIView):
    """
    Endpoint de health check pour le cache.
    Vérifie que le système de cache fonctionne.
    
    GET /api/health/cache/
    """
    permission_classes = []
    authentication_classes = []
    
    def get(self, request):
        """Vérifie le système de cache."""
        health_status = {
            "status": "healthy",
            "timestamp": time.time(),
            "cache": {}
        }
        
        try:
            # Test d'écriture
            cache_key = "health_check_test"
            cache.set(cache_key, "ok", 10)
            
            # Test de lecture
            value = cache.get(cache_key)
            if value == "ok":
                health_status["cache"]["status"] = "ok"
                health_status["cache"]["message"] = "Cache is working"
            else:
                health_status["status"] = "unhealthy"
                health_status["cache"]["status"] = "error"
                health_status["cache"]["message"] = "Cache read/write test failed"
            
            # Nettoyer
            cache.delete(cache_key)
            
        except Exception as e:
            health_status["status"] = "unhealthy"
            health_status["cache"]["status"] = "error"
            health_status["cache"]["message"] = str(e)
        
        http_status = (
            status.HTTP_200_OK 
            if health_status["status"] == "healthy" 
            else status.HTTP_503_SERVICE_UNAVAILABLE
        )
        
        return Response(health_status, status=http_status)


class HealthCheckFullView(APIView):
    """
    Endpoint de health check complet.
    Vérifie tous les composants de l'application.
    
    GET /api/health/full/
    """
    permission_classes = []
    authentication_classes = []
    
    def get(self, request):
        """Vérifie tous les composants."""
        health_status = {
            "status": "healthy",
            "timestamp": time.time(),
            "service": "INTIA ASSURANCE API",
            "checks": {}
        }
        
        # Vérification de la base de données
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
            health_status["checks"]["database"] = "ok"
        except Exception as e:
            health_status["status"] = "unhealthy"
            health_status["checks"]["database"] = f"error: {str(e)}"
        
        # Vérification du cache
        try:
            cache.set("health_check", "ok", 10)
            if cache.get("health_check") == "ok":
                health_status["checks"]["cache"] = "ok"
            else:
                health_status["status"] = "unhealthy"
                health_status["checks"]["cache"] = "error"
            cache.delete("health_check")
        except Exception as e:
            health_status["checks"]["cache"] = f"error: {str(e)}"
        
        # Vérification de l'espace disque (optionnel, nécessite psutil)
        if PSUTIL_AVAILABLE:
            try:
                disk = psutil.disk_usage('/')
                disk_percent_free = (disk.free / disk.total) * 100
                health_status["checks"]["disk"] = {
                    "status": "ok" if disk_percent_free > 10 else "warning",
                    "free_percent": round(disk_percent_free, 2)
                }
                if disk_percent_free < 10:
                    health_status["status"] = "unhealthy"
            except Exception as e:
                health_status["checks"]["disk"] = f"error: {str(e)}"
        else:
            health_status["checks"]["disk"] = "not_available"
        
        # Déterminer le code HTTP
        http_status = (
            status.HTTP_200_OK 
            if health_status["status"] == "healthy" 
            else status.HTTP_503_SERVICE_UNAVAILABLE
        )
        
        return Response(health_status, status=http_status)

