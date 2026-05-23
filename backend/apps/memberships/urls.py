from django.urls import path
from .views import MembershipListCreateView, MembershipDetailView, MyMembershipView

urlpatterns = [
    path('', MembershipListCreateView.as_view(), name='memberships'),
    path('<int:pk>/', MembershipDetailView.as_view(), name='membership_detail'),
    path('my/', MyMembershipView.as_view(), name='my_memberships'),
]
