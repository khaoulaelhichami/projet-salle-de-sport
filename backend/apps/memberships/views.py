from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils import timezone
from .models import Membership
from .serializers import MembershipSerializer
from apps.users.views import IsAdminRole


class MembershipListCreateView(generics.ListCreateAPIView):
    serializer_class = MembershipSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            qs = Membership.objects.all()
            member_id = self.request.query_params.get('member_id')
            status_filter = self.request.query_params.get('status')
            if member_id:
                qs = qs.filter(member_id=member_id)
            if status_filter:
                qs = qs.filter(status=status_filter)
            return qs
        return Membership.objects.filter(member=user)

    def perform_create(self, serializer):
        serializer.save()


class MembershipDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MembershipSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin' or user.is_superuser:
            return Membership.objects.all()
        return Membership.objects.filter(member=user)


class MyMembershipView(generics.ListAPIView):
    serializer_class = MembershipSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Membership.objects.filter(member=self.request.user).order_by('-created_at')
