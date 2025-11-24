from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from users.permissions import IsAdmin, IsSupervisor, IsCajero
from .models import Sale
from .serializers import SaleSerializer

class SaleViewSet(ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated & (IsAdmin | IsSupervisor | IsCajero)]
