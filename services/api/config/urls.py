from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.core.views import LocationViewSet, health

router = DefaultRouter()
router.register('locations', LocationViewSet, basename='location')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/health', health, name='health'),
    path('api/v1/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v1/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/v1/', include(router.urls)),
]
