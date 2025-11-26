from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import SuccursaleViewSet, UserViewSet, ClientViewSet, AssuranceViewSet, MeView
from .health_views import (
    HealthCheckView,
    HealthCheckDBView,
    HealthCheckCacheView,
    HealthCheckFullView,
)

router = DefaultRouter()
router.register("succursales", SuccursaleViewSet, basename="succursale")
router.register("users", UserViewSet, basename="user")
router.register("clients", ClientViewSet, basename="client")
router.register("assurances", AssuranceViewSet, basename="assurance")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("auth/me/", MeView.as_view(), name="auth_me"),
    # Health check endpoints
    path("health/", HealthCheckView.as_view(), name="health_check"),
    path("health/db/", HealthCheckDBView.as_view(), name="health_check_db"),
    path("health/cache/", HealthCheckCacheView.as_view(), name="health_check_cache"),
    path("health/full/", HealthCheckFullView.as_view(), name="health_check_full"),
]