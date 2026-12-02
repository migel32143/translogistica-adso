from django.contrib import admin
from .models import VehiculoFlota


@admin.register(VehiculoFlota)
class VehiculoFlotaAdmin(admin.ModelAdmin):
    list_display = ('placa', 'marca', 'linea_modelo', 'tipo_combustible',
                    'kilometraje_actual', 'conductor_asignado', 'en_servicio')
    search_fields = ('placa', 'marca', 'conductor_asignado')
