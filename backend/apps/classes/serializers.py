from rest_framework import serializers
from .models import GymClass, ClassReservation
from apps.users.serializers import UserMiniSerializer


class GymClassSerializer(serializers.ModelSerializer):
    coach_detail = UserMiniSerializer(source='coach', read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    spots_remaining = serializers.IntegerField(read_only=True)
    reservation_count = serializers.SerializerMethodField()

    class Meta:
        model = GymClass
        fields = '__all__'
        read_only_fields = ('created_at',)

    def get_reservation_count(self, obj):
        return obj.reservations.filter(status='confirmed').count()


class ClassReservationSerializer(serializers.ModelSerializer):
    member_detail = UserMiniSerializer(source='member', read_only=True)
    class_detail = GymClassSerializer(source='gym_class', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = ClassReservation
        fields = '__all__'
        read_only_fields = ('reservation_date',)
