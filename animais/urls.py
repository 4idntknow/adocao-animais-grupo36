from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AnimalViewSet, resumo

router = DefaultRouter()
router.register(r'animais', AnimalViewSet, basename='animal')

urlpatterns = [
    path('animais/resumo/', resumo),
    path('', include(router.urls)),
]