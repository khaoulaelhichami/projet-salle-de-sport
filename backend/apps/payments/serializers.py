from rest_framework import serializers
from .models import Payment
from apps.users.serializers import UserMiniSerializer
from apps.memberships.serializers import MembershipSerializer


class PaymentSerializer(serializers.ModelSerializer):
    member_detail = UserMiniSerializer(source='member', read_only=True)
    membership_detail = MembershipSerializer(source='membership', read_only=True)
    payment_method_display = serializers.CharField(source='get_payment_method_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ('created_at', 'payment_date')
