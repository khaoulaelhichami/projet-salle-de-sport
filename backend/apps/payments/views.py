from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, Count
from django.utils import timezone
from .models import Payment
from .serializers import PaymentSerializer
from apps.users.views import IsAdminRole


class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            qs = Payment.objects.all()
            member_id = self.request.query_params.get('member_id')
            status_f = self.request.query_params.get('status')
            if member_id:
                qs = qs.filter(member_id=member_id)
            if status_f:
                qs = qs.filter(status=status_f)
            return qs
        return Payment.objects.filter(member=self.request.user)

    def perform_create(self, serializer):
        serializer.save()


class PaymentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PaymentSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            return Payment.objects.all()
        return Payment.objects.filter(member=user)


class PaymentStatsView(APIView):
    permission_classes = (IsAdminRole,)

    def get(self, request):
        now = timezone.now()
        monthly = Payment.objects.filter(
            payment_date__year=now.year,
            payment_date__month=now.month,
            status='paid',
        ).aggregate(total=Sum('amount'))['total'] or 0

        annual = Payment.objects.filter(
            payment_date__year=now.year,
            status='paid',
        ).aggregate(total=Sum('amount'))['total'] or 0

        return Response({
            'monthly_revenue': float(monthly),
            'annual_revenue': float(annual),
        })
