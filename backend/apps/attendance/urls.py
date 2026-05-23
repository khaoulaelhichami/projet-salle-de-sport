from django.urls import path
from .views import AttendanceListCreateView, AttendanceDetailView, CheckInView, CheckOutView

urlpatterns = [
    path('', AttendanceListCreateView.as_view(), name='attendance'),
    path('<int:pk>/', AttendanceDetailView.as_view(), name='attendance_detail'),
    path('checkin/', CheckInView.as_view(), name='checkin'),
    path('checkout/', CheckOutView.as_view(), name='checkout'),
]
