from rest_framework import serializers
from .models import VehiculoFlota


class VehiculoFlotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = VehiculoFlota
        fields = '__all__'
