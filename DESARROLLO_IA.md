# Registro de Apoyo de Inteligencia Artificial (`DESARROLLO_IA.md`)

En este documento se registra cómo se utilizó inteligencia artificial como apoyo durante el desarrollo de **RutaSur Fleet & Service API**, siguiendo el criterio de evaluación 3.1.2.

## 1. Áreas donde se utilizó apoyo de IA
- **Configuración inicial y seguridad:** revisión de la configuración de `djangorestframework`, `djangorestframework-simplejwt` y separación de credenciales sensibles (`SECRET_KEY` y acceso a MySQL) mediante `python-dotenv`, `.env` y `.env.example` para evitar exponer claves en el repositorio Git.
- **Validaciones en serializers:** apoyo en la estructura de métodos `validate_<campo>` y `validate` para cubrir tanto creaciones (`POST`) como actualizaciones parciales (`PATCH`), asegurando que las reglas de negocio (RUT, año, patente, costo positivo, categoría inactiva y diagnóstico mínimo en estado `FINALIZADA`) retornen `400 Bad Request` con mensajes claros en JSON.
- **Autenticación JWT y permisos por rol:** diseño de clases de permisos personalizadas en `taller/permissions.py` para restringir las operaciones según el grupo del usuario autenticado (`Administrador`, `Tecnico`, `Cliente`), bloqueando accesos sin token (`401`) y acciones no autorizadas por rol (`403`).
- **Manejo de integridad referencial (`PROTECT`):** captura de la excepción `ProtectedError` en las vistas de `Vehiculo` y `CategoriaServicio` para responder `400 Bad Request` en JSON en lugar de un error `500` cuando se intenta eliminar un registro con órdenes asociadas.
- **Pruebas y documentación:** armado de la colección de pruebas `RutaSurAPI_Postman_Collection.json` y estructura base del `README.md`.

## 2. Revisión y ajustes manuales realizados
- **Simplificación de `settings.py`:** se ajustó la lectura de variables de entorno para mantener una configuración clara y acorde al proyecto visto en clases (usando `PyMySQL` y zona horaria `America/Santiago`).
- **Elección del enfoque de vistas:** se evaluaron las alternativas vistas en clases (`@api_view`, `APIView`, `Mixins` y `ModelViewSet`) y se optó por `ModelViewSet` con `DefaultRouter` para evitar repetición de código en los 4 CRUD manteniendo compatibilidad con los 5 métodos HTTP exigidos.
- **Verificación local:** se ejecutaron las migraciones contra MySQL, se cargaron los datos mínimos con `cargar_datos.py` y se probaron manualmente los endpoints, códigos de estado (`200`, `201`, `204`, `400`, `401`, `403`, `404`) y respuestas JSON en el servidor local.