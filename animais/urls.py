from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AnimalViewSet, AbrigoViewSet, AdotanteViewSet, AdocaoViewSet, resumo

router = DefaultRouter()
router.register(r'animais', AnimalViewSet, basename='animal')
router.register(r'abrigos', AbrigoViewSet, basename='abrigo')
router.register(r'adotantes', AdotanteViewSet, basename='adotante')
router.register(r'adocoes', AdocaoViewSet, basename='adocao')

urlpatterns = [
    path('animais/resumo/', resumo),
    path('', include(router.urls)),
]
