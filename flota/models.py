from django.db import models


class VehiculoFlota(models.Model):
    class TipoCombustible(models.TextChoices):
        GASOLINA = 'Gasolina', 'Gasolina'
        DIESEL = 'Diésel', 'Diésel'
        HIBRIDO = 'Híbrido', 'Híbrido'
        ELECTRICO = 'Eléctrico', 'Eléctrico'

    placa = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=60)
    linea_modelo = models.CharField(max_length=60)
    anio_fabricacion = models.PositiveIntegerField()
    tipo_combustible = models.CharField(max_length=10, choices=TipoCombustible.choices)
    kilometraje_actual = models.PositiveIntegerField()
    vencimiento_soat = models.DateField()
    vencimiento_tecnomecanica = models.DateField()
    conductor_asignado = models.CharField(max_length=120)
    en_servicio = models.BooleanField(default=True)

    class Meta:
        db_table = 'vehiculoflota'
        verbose_name = 'vehículo de la flota'
        verbose_name_plural = 'vehículos de la flota'
        ordering = ['placa']

    def __str__(self):
        return f"{self.placa} - {self.marca} {self.linea_modelo}"
