from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ImagenViewSet, guardar_desde_lambda

router = DefaultRouter()
router.register(r'imagenes', ImagenViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('guardar-lambda/', guardar_desde_lambda),
]