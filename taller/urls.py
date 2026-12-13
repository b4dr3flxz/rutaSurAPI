from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    ClienteViewSet,
    CategoriaServicioViewSet,
    VehiculoViewSet,
    OrdenTrabajoViewSet,
)

router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'categorias', CategoriaServicioViewSet, basename='categoria')
router.register(r'vehiculos', VehiculoViewSet, basename='vehiculo')
router.register(r'ordenes', OrdenTrabajoViewSet, basename='orden')

urlpatterns = [
    path('', include(router.urls)),
]