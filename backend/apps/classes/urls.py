from django.urls import path
from .views import (
    GymClassListCreateView, GymClassDetailView,
    ReservationListCreateView, ReservationDetailView,
    CoachClassesView,
)

urlpatterns = [
    path('', GymClassListCreateView.as_view(), name='classes'),
    path('<int:pk>/', GymClassDetailView.as_view(), name='class_detail'),
    path('reservations/', ReservationListCreateView.as_view(), name='reservations'),
    path('reservations/<int:pk>/', ReservationDetailView.as_view(), name='reservation_detail'),
    path('my-classes/', CoachClassesView.as_view(), name='coach_classes'),
]
