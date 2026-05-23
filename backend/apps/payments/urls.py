from django.urls import path
from .views import PaymentListCreateView, PaymentDetailView, PaymentStatsView

urlpatterns = [
    path('', PaymentListCreateView.as_view(), name='payments'),
    path('<int:pk>/', PaymentDetailView.as_view(), name='payment_detail'),
    path('stats/', PaymentStatsView.as_view(), name='payment_stats'),
]
