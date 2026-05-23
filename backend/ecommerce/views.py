from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.db.models import Sum, Count

from apps.memberships.models import Membership
from apps.payments.models import Payment
from apps.classes.models import GymClass
from apps.attendance.models import Attendance
from apps.equipments.models import Equipment
from apps.notifications.models import Notification
from apps.users.views import IsAdminRole

User = get_user_model()


class AdminDashboardStatsView(APIView):
    permission_classes = (IsAdminRole,)

    def get(self, request):
        now = timezone.now()
        today = now.date()

        total_members = User.objects.filter(role='member').count()
        active_members = User.objects.filter(role='member', is_active=True).count()
        total_coaches = User.objects.filter(role='coach').count()
        total_classes = GymClass.objects.count()
        today_classes = GymClass.objects.filter(date=today).count()
        today_attendance = Attendance.objects.filter(check_in__date=today).count()

        active_memberships = Membership.objects.filter(status='active').count()
        expiring_soon = Membership.objects.filter(
            status='active',
            end_date__lte=today + timezone.timedelta(days=7),
        ).count()

        monthly_revenue = Payment.objects.filter(
            payment_date__year=now.year,
            payment_date__month=now.month,
            status='paid',
        ).aggregate(total=Sum('amount'))['total'] or 0

        annual_revenue = Payment.objects.filter(
            payment_date__year=now.year,
            status='paid',
        ).aggregate(total=Sum('amount'))['total'] or 0

        equipment_count = Equipment.objects.count()
        equipment_needing_maintenance = Equipment.objects.filter(
            condition__in=['poor', 'out_of_service']
        ).count()

        unread_notifications = Notification.objects.filter(is_read=False).count()

        monthly_data = []
        for month in range(1, 13):
            rev = Payment.objects.filter(
                payment_date__year=now.year,
                payment_date__month=month,
                status='paid',
            ).aggregate(total=Sum('amount'))['total'] or 0
            monthly_data.append({'month': month, 'revenue': float(rev)})

        return Response({
            'total_members': total_members,
            'active_members': active_members,
            'total_coaches': total_coaches,
            'total_classes': total_classes,
            'today_classes': today_classes,
            'today_attendance': today_attendance,
            'active_memberships': active_memberships,
            'expiring_soon': expiring_soon,
            'monthly_revenue': float(monthly_revenue),
            'annual_revenue': float(annual_revenue),
            'equipment_count': equipment_count,
            'equipment_needing_maintenance': equipment_needing_maintenance,
            'unread_notifications': unread_notifications,
            'monthly_chart_data': monthly_data,
        })
