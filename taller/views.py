from django.shortcuts import render
from django.db.models import ProtectedError
from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from .permissions import PermisoAdminOTecnicoLectura, PermisoTaller
from .serializers import (
    ClienteSerializer,
    CategoriaServicioSerializer,
    VehiculoSerializer,
    OrdenTrabajoSerializer,
)

# Create your views here.

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [PermisoAdminOTecnicoLectura]


class CategoriaServicioViewSet(viewsets.ModelViewSet):
    serializer_class = CategoriaServicioSerializer
    permission_classes = [PermisoAdminOTecnicoLectura]

    def get_queryset(self):
        queryset = CategoriaServicio.objects.all()
        activa = self.request.query_params.get('activa')

        if activa is not None:
            if activa.lower() == 'true':
                queryset = queryset.filter(activa=True)
            elif activa.lower() == 'false':
                queryset = queryset.filter(activa=False)

        return queryset

    def destroy(self, request, *args, **kwargs):
        categoria = self.get_object()
        try:
            categoria.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ProtectedError:
            return Response(
                {'error': 'No se puede eliminar la categoría porque tiene órdenes asociadas.'},
                status=status.HTTP_400_BAD_REQUEST,
            )


class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.select_related('propietario').all()
    serializer_class = VehiculoSerializer
    permission_classes = [PermisoTaller]

    def destroy(self, request, *args, **kwargs):
        vehiculo = self.get_object()
        try:
            vehiculo.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ProtectedError:
            return Response(
                {'error': 'No se puede eliminar el vehículo porque tiene órdenes asociadas.'},
                status=status.HTTP_400_BAD_REQUEST,
            )


class OrdenTrabajoViewSet(viewsets.ModelViewSet):
    queryset = OrdenTrabajo.objects.select_related('vehiculo', 'categoria').all()
    serializer_class = OrdenTrabajoSerializer
    permission_classes = [PermisoTaller]