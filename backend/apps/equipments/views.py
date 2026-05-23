from rest_framework import generics, permissions
from .models import Equipment, MaintenanceRecord
from .serializers import EquipmentSerializer, MaintenanceRecordSerializer
from apps.users.views import IsAdminRole


class EquipmentListCreateView(generics.ListCreateAPIView):
    serializer_class = EquipmentSerializer
    queryset = Equipment.objects.all()

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminRole()]
        return [permissions.IsAuthenticated()]


class EquipmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EquipmentSerializer
    queryset = Equipment.objects.all()

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        return [IsAdminRole()]


class MaintenanceRecordListCreateView(generics.ListCreateAPIView):
    serializer_class = MaintenanceRecordSerializer
    permission_classes = (IsAdminRole,)

    def get_queryset(self):
        equipment_id = self.kwargs.get('equipment_pk')
        return MaintenanceRecord.objects.filter(equipment_id=equipment_id)

    def perform_create(self, serializer):
        serializer.save(equipment_id=self.kwargs.get('equipment_pk'))
