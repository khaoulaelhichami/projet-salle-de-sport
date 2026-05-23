from rest_framework import serializers
from .models import Attendance
from apps.users.serializers import UserMiniSerializer


class AttendanceSerializer(serializers.ModelSerializer):
    member_detail = UserMiniSerializer(source='member', read_only=True)
    duration = serializers.FloatField(read_only=True)

    class Meta:
        model = Attendance
        fields = '__all__'
        read_only_fields = ('created_at',)
