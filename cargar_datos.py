import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rutaSurAPI.settings')
django.setup()

from django.contrib.auth.models import User, Group
from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo

grupo_admin, _ = Group.objects.get_or_create(name='Administrador')
grupo_tecnico, _ = Group.objects.get_or_create(name='Tecnico')
grupo_cliente, _ = Group.objects.get_or_create(name='Cliente')

if not User.objects.filter(username='admin').exists():
    admin_user = User.objects.create_superuser('admin', 'admin@rutasur.cl', 'Admin1234!')
    admin_user.groups.add(grupo_admin)

if not User.objects.filter(username='tecnico1').exists():
    tec_user = User.objects.create_user('tecnico1', 'tecnico@rutasur.cl', 'Tecnico1234!')
    tec_user.groups.add(grupo_tecnico)

if not User.objects.filter(username='cliente1').exists():
    cli_user = User.objects.create_user('cliente1', 'cliente@rutasur.cl', 'Cliente1234!')
    cli_user.groups.add(grupo_cliente)

c1, _ = Cliente.objects.get_or_create(
    rut='15234567-8',
    defaults={
        'nombre': 'Carlos Muñoz',
        'correo': 'carlos.munoz@correo.cl',
        'telefono': '+56981234567',
    },
)
c2, _ = Cliente.objects.get_or_create(
    rut='18765432-K',
    defaults={
        'nombre': 'María Fernanda Soto',
        'correo': 'mf.soto@correo.cl',
        'telefono': '+56987654321',
    },
)
c3, _ = Cliente.objects.get_or_create(
    rut='12987654-3',
    defaults={
        'nombre': 'Transportes del Maule Ltda.',
        'correo': 'contacto@transportesmaule.cl',
        'telefono': '+56971112233',
    },
)

cat1, _ = CategoriaServicio.objects.get_or_create(
    nombre='Mantención Preventiva',
    defaults={
        'descripcion': 'Cambio de aceite, filtros y revisión general de kilometraje.',
        'activa': True,
    },
)
cat2, _ = CategoriaServicio.objects.get_or_create(
    nombre='Sistema de Frenos',
    defaults={
        'descripcion': 'Revisión y cambio de pastillas, discos y líquido de frenos.',
        'activa': True,
    },
)
cat3, _ = CategoriaServicio.objects.get_or_create(
    nombre='Desabolladura y Pintura',
    defaults={
        'descripcion': 'Servicio temporalmente suspendido por remodelación de taller.',
        'activa': False,
    },
)

v1, _ = Vehiculo.objects.get_or_create(
    patente='ABCD12',
    defaults={'marca': 'Toyota', 'modelo': 'Hilux', 'anio': 2021, 'propietario': c1},
)
v2, _ = Vehiculo.objects.get_or_create(
    patente='EFGH34',
    defaults={'marca': 'Hyundai', 'modelo': 'Tucson', 'anio': 2019, 'propietario': c2},
)
v3, _ = Vehiculo.objects.get_or_create(
    patente='IJKL56',
    defaults={'marca': 'Chevrolet', 'modelo': 'N400 Max', 'anio': 2022, 'propietario': c3},
)
v4, _ = Vehiculo.objects.get_or_create(
    patente='MNOP78',
    defaults={'marca': 'Nissan', 'modelo': 'NP300', 'anio': 2020, 'propietario': c3},
)

ordenes = [
    ('OT-001', v1, cat1, 'Cambio de aceite sintético y filtro de aire 40.000 km.', 85000, 'FINALIZADA'),
    ('OT-002', v1, cat2, 'Revisión de pastillas delanteras con desgaste leve.', 65000, 'EN_REPARACION'),
    ('OT-003', v2, cat1, 'Mantención preventiva básica de 30.000 km.', 78000, 'INGRESADA'),
    ('OT-004', v3, cat2, 'Cambio completo de discos y pastillas en eje delantero.', 145000, 'FINALIZADA'),
    ('OT-005', v4, cat1, 'Revisión de niveles, correas y filtro de combustible.', 92000, 'EN_REPARACION'),
    ('OT-006', v2, cat2, 'Ruido al frenar en baja velocidad, pendiente revisión.', 45000, 'INGRESADA'),
]

for folio, vehiculo, categoria, diagnostico, costo, estado in ordenes:
    OrdenTrabajo.objects.get_or_create(
        folio=folio,
        defaults={
            'vehiculo': vehiculo,
            'categoria': categoria,
            'diagnostico': diagnostico,
            'costo_total': costo,
            'estado': estado,
        },
    )

print('Datos iniciales cargados correctamente.')