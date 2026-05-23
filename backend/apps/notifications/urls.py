from django.urls import path
from .views import (
    NotificationListView, NotificationMarkReadView,
    NotificationMarkAllReadView, AdminCreateNotificationView,
)

urlpatterns = [
    path('', NotificationListView.as_view(), name='notifications'),
    path('create/', AdminCreateNotificationView.as_view(), name='notification_create'),
    path('<int:pk>/read/', NotificationMarkReadView.as_view(), name='notification_read'),
    path('read-all/', NotificationMarkAllReadView.as_view(), name='notification_read_all'),
]
