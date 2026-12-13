from rest_framework.permissions import BasePermission, SAFE_METHODS


def es_admin(user):
    return user.is_superuser or user.groups.filter(name='Administrador').exists()


def es_tecnico(user):
    return user.groups.filter(name='Tecnico').exists()


class PermisoAdminOTecnicoLectura(BasePermission):
    """
    Para Clientes y Categorías:
    - Admin: CRUD completo.
    - Técnico y Cliente autenticado: solo lectura (GET).
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if es_admin(request.user):
            return True

        if request.method in SAFE_METHODS:
            return True

        return False


class PermisoTaller(BasePermission):
    """
    Para Vehículos y Órdenes de Trabajo:
    - Admin: CRUD completo.
    - Técnico: GET, POST, PUT, PATCH (no puede eliminar).
    - Cliente autenticado: solo lectura (GET).
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if es_admin(request.user):
            return True

        if es_tecnico(request.user):
            return request.method in ['GET', 'HEAD', 'OPTIONS', 'POST', 'PUT', 'PATCH']

        if request.method in SAFE_METHODS:
            return True

        return False