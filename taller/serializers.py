import re
from rest_framework import serializers
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'rut', 'nombre', 'correo', 'telefono']

    def validate_rut(self, value):
        if ' ' in value:
            raise serializers.ValidationError(
                "El RUT no debe contener espacios."
            )

        rut_normalizado = value.replace('.', '').upper()
        if not re.match(r'^\d{7,8}-[\dK]$', rut_normalizado):
            raise serializers.ValidationError(
                "El RUT debe tener formato válido con guion verificador (ej: 12345678-9)."
            )
        return rut_normalizado


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = ['id', 'nombre', 'descripcion', 'activa']


class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(
        source='propietario.nombre',
        read_only=True,
    )
    propietario_rut = serializers.CharField(
        source='propietario.rut',
        read_only=True,
    )

    class Meta:
        model = Vehiculo
        fields = [
            'id',
            'patente',
            'marca',
            'modelo',
            'anio',
            'propietario',
            'propietario_nombre',
            'propietario_rut',
        ]

    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError(
                "El año del vehículo debe estar comprendido entre 1960 y 2027."
            )
        return value

    def validate_patente(self, value):
        patente_normalizada = value.strip().upper()
        if not patente_normalizada.isalnum() or len(patente_normalizada) < 6:
            raise serializers.ValidationError(
                "La patente debe contener al menos 6 caracteres alfanuméricos."
            )
        return patente_normalizada


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(
        source='vehiculo.patente',
        read_only=True,
    )
    categoria_nombre = serializers.CharField(
        source='categoria.nombre',
        read_only=True,
    )

    class Meta:
        model = OrdenTrabajo
        fields = [
            'id',
            'folio',
            'vehiculo',
            'vehiculo_patente',
            'categoria',
            'categoria_nombre',
            'diagnostico',
            'costo_total',
            'estado',
            'fecha_creacion',
        ]
        read_only_fields = ['fecha_creacion']

    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "El costo_total debe ser estrictamente mayor a 0."
            )
        return value

    def validate(self, attrs):
        categoria = attrs.get(
            'categoria',
            self.instance.categoria if self.instance else None,
        )
        estado = attrs.get(
            'estado',
            self.instance.estado if self.instance else 'INGRESADA',
        )
        diagnostico = attrs.get(
            'diagnostico',
            self.instance.diagnostico if self.instance else '',
        )

        if categoria and not categoria.activa:
            raise serializers.ValidationError({
                'categoria': (
                    f"No se puede asociar la orden a la categoría '{categoria.nombre}' "
                    "porque se encuentra inactiva."
                )
            })

        if estado == 'FINALIZADA' and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                'diagnostico': (
                    "Para registrar o actualizar una orden en estado FINALIZADA, "
                    "el diagnóstico debe tener al menos 15 caracteres."
                )
            })

        return attrs