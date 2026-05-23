from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import GymClass, ClassReservation
from .serializers import GymClassSerializer, ClassReservationSerializer
from apps.users.views import IsAdminRole


class GymClassListCreateView(generics.ListCreateAPIView):
    serializer_class = GymClassSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        qs = GymClass.objects.all()
        category = self.request.query_params.get('category')
        coach_id = self.request.query_params.get('coach_id')
        date_from = self.request.query_params.get('date_from')
        date_to = self.request.query_params.get('date_to')
        if category:
            qs = qs.filter(category=category)
        if coach_id:
            qs = qs.filter(coach_id=coach_id)
        if date_from:
            qs = qs.filter(date__gte=date_from)
        if date_to:
            qs = qs.filter(date__lte=date_to)
        return qs

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdminRole()]
        return [permissions.IsAuthenticated()]


class GymClassDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = GymClassSerializer
    queryset = GymClass.objects.all()

    def get_permissions(self):
        if self.request.method == 'GET':
            return [permissions.IsAuthenticated()]
        return [IsAdminRole()]


class ReservationListCreateView(generics.ListCreateAPIView):
    serializer_class = ClassReservationSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            class_id = self.request.query_params.get('class_id')
            qs = ClassReservation.objects.all()
            if class_id:
                qs = qs.filter(gym_class_id=class_id)
            return qs
        return ClassReservation.objects.filter(member=user)

    def perform_create(self, serializer):
        serializer.save(member=self.request.user)


class ReservationDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ClassReservationSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            return ClassReservation.objects.all()
        return ClassReservation.objects.filter(member=user)


class CoachClassesView(generics.ListAPIView):
    serializer_class = GymClassSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return GymClass.objects.filter(coach=self.request.user)
