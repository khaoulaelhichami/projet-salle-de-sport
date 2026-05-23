from django.urls import path
from .views import EquipmentListCreateView, EquipmentDetailView, MaintenanceRecordListCreateView

urlpatterns = [
    path('', EquipmentListCreateView.as_view(), name='equipments'),
    path('<int:pk>/', EquipmentDetailView.as_view(), name='equipment_detail'),
    path('<int:equipment_pk>/maintenance/', MaintenanceRecordListCreateView.as_view(), name='maintenance_records'),
]
