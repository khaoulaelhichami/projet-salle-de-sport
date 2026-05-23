from rest_framework import serializers
from .models import Membership
from apps.users.serializers import UserMiniSerializer


class MembershipSerializer(serializers.ModelSerializer):
    member_detail = UserMiniSerializer(source='member', read_only=True)
    membership_type_display = serializers.CharField(source='get_membership_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Membership
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
