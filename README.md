# RutaSur Fleet & Service API (`rutaSurAPI`)

API RESTful desarrollada con Django y Django REST Framework (DRF) para la gestión de clientes, categorías de servicio, vehículos y órdenes de trabajo del centro automotriz **RutaSur Fleet & Service**. Toda la comunicación se realiza en formato JSON y los endpoints están protegidos mediante autenticación JWT y permisos por rol.

## Tecnologías utilizadas
- Python 3.12+
- Django
- Django REST Framework
- djangorestframework-simplejwt (autenticación JWT)
- MySQL (conector PyMySQL)
- python-dotenv

## Instalación y puesta en marcha

1. **Clonar el repositorio y entrar a la carpeta del proyecto:**
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd rutaSurAPI
   ```

2. **Crear y activar el entorno virtual (Windows PowerShell):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Instalar dependencias:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno:**
   - Crea un archivo `.env` en la raíz del proyecto tomando como base `.env.example`.
   - Completa tu `SECRET_KEY` y las credenciales locales de MySQL (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`).

5. **Crear la base de datos en MySQL:**
   ```sql
   CREATE DATABASE rutasur_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
   *(También puedes importar directamente el respaldo `rutasur_db.sql` incluido en el repositorio).*

6. **Aplicar migraciones y cargar datos de prueba:**
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   python cargar_datos.py
   ```

7. **Ejecutar el servidor de desarrollo:**
   ```powershell
   python manage.py runserver
   ```

## Usuarios de prueba y roles (JWT)

El script `cargar_datos.py` crea tres usuarios con distintos niveles de permiso:

| Usuario | Contraseña | Rol | Permisos |
| :--- | :--- | :--- | :--- |
| `admin` | `Admin1234!` | Administrador | CRUD completo en los 4 recursos |
| `tecnico1` | `Tecnico1234!` | Técnico | Lectura en clientes/categorías; crear y editar en vehículos/órdenes (sin eliminar) |
| `cliente1` | `Cliente1234!` | Cliente | Solo lectura (`GET`) en los recursos |

## Endpoints disponibles

### Autenticación JWT
| Método | Ruta | Descripción |
| :--- | :--- | :--- |
| `POST` | `/api/token/` | Obtiene `access` y `refresh` token |
| `POST` | `/api/token/refresh/` | Renueva el `access` token |

### Recursos de la API
Todas las rutas requieren el header `Authorization: Bearer <access_token>`.

| Recurso | Rutas | Métodos |
| :--- | :--- | :--- |
| **Clientes** | `/api/clientes/` y `/api/clientes/<id>/` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| **Categorías** | `/api/categorias/` y `/api/categorias/<id>/` | `GET` (soporta `?activa=true` / `false`), `POST`, `PUT`, `PATCH`, `DELETE` |
| **Vehículos** | `/api/vehiculos/` y `/api/vehiculos/<id>/` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| **Órdenes** | `/api/ordenes/` y `/api/ordenes/<id>/` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |

## Ejemplos de Payload JSON

### Obtener Token (`POST /api/token/`)
```json
{
  "username": "admin",
  "password": "Admin1234!"
}
```

### Crear Cliente (`POST /api/clientes/`)
```json
{
  "rut": "19.456.789-k",
  "nombre": "Diego Paredes",
  "correo": "diego.paredes@correo.cl",
  "telefono": "+56991234567"
}
```

### Crear Vehículo (`POST /api/vehiculos/`)
```json
{
  "patente": "qrzt99",
  "marca": "Kia",
  "modelo": "Morning",
  "anio": 2023,
  "propietario": 1
}
```

### Crear Orden de Trabajo (`POST /api/ordenes/`)
```json
{
  "folio": "OT-100",
  "vehiculo": 1,
  "categoria": 1,
  "diagnostico": "Revisión completa de filtro de aire y cambio de bujías.",
  "costo_total": "55000.00",
  "estado": "INGRESADA"
}
```

## Validaciones de negocio implementadas
- **Cliente:** RUT sin espacios, con guion verificador y normalizado antes de guardar.
- **Vehículo:** año entre 1960 y 2027; patente normalizada a mayúsculas y con al menos 6 caracteres alfanuméricos.
- **Orden de Trabajo:** `costo_total` estrictamente mayor a 0; no permite asociar categorías con `activa=False`; no permite guardar en estado `FINALIZADA` si el diagnóstico tiene menos de 15 caracteres.
- **Integridad referencial:** `Vehiculo` usa `CASCADE` hacia `Cliente`; `OrdenTrabajo` usa `PROTECT` hacia `Vehiculo` y `CategoriaServicio` (devolviendo `400 Bad Request` en JSON si se intenta borrar un registro con órdenes asociadas).

## Pruebas
Importar el archivo `RutaSurAPI_Postman_Collection.json` en Postman o Thunder Client para probar los casos de autenticación, CRUD exitoso (`200`/`201`/`204`), errores de validación (`400`) y recursos inexistentes (`404`).