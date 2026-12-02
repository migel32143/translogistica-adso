from rest_framework import viewsets
from .models import VehiculoFlota
from .serializers import VehiculoFlotaSerializer


class VehiculoFlotaViewSet(viewsets.ModelViewSet):
    """CRUD completo: GET, POST, PUT, PATCH y DELETE sobre /api/vehiculos/."""
    queryset = VehiculoFlota.objects.all()
    serializer_class = VehiculoFlotaSerializer
