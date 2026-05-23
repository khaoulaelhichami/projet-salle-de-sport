from django.urls import path
from .views import (
    OrderListView, CreateOrderView, OrderDetailView,
    CancelOrderView, AdminOrderListView, AdminUpdateOrderView,
    AdminDashboardStatsView,
)

urlpatterns = [
    path('', OrderListView.as_view(), name='order_list'),
    path('create/', CreateOrderView.as_view(), name='create_order'),
    path('<int:order_id>/', OrderDetailView.as_view(), name='order_detail'),
    path('<int:order_id>/cancel/', CancelOrderView.as_view(), name='cancel_order'),
    path('admin/all/', AdminOrderListView.as_view(), name='admin_order_list'),
    path('admin/<int:order_id>/update/', AdminUpdateOrderView.as_view(), name='admin_update_order'),
    path('admin/stats/', AdminDashboardStatsView.as_view(), name='admin_stats'),
]
