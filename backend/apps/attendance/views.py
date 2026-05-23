from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import Attendance
from .serializers import AttendanceSerializer
from apps.users.views import IsAdminRole


class AttendanceListCreateView(generics.ListCreateAPIView):
    serializer_class = AttendanceSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            qs = Attendance.objects.all()
            member_id = self.request.query_params.get('member_id')
            date = self.request.query_params.get('date')
            if member_id:
                qs = qs.filter(member_id=member_id)
            if date:
                qs = qs.filter(check_in__date=date)
            return qs
        return Attendance.objects.filter(member=user)

    def perform_create(self, serializer):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            serializer.save()
        else:
            serializer.save(member=user)


class AttendanceDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = AttendanceSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            return Attendance.objects.all()
        return Attendance.objects.filter(member=user)


class CheckInView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        member = request.user
        active = Attendance.objects.filter(member=member, check_out__isnull=True).first()
        if active:
            return Response({'detail': 'Already checked in.'}, status=status.HTTP_400_BAD_REQUEST)
        record = Attendance.objects.create(member=member, check_in=timezone.now())
        return Response(AttendanceSerializer(record).data, status=status.HTTP_201_CREATED)


class CheckOutView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def post(self, request):
        member = request.user
        active = Attendance.objects.filter(member=member, check_out__isnull=True).first()
        if not active:
            return Response({'detail': 'Not checked in.'}, status=status.HTTP_400_BAD_REQUEST)
        active.check_out = timezone.now()
        active.save()
        return Response(AttendanceSerializer(active).data)
