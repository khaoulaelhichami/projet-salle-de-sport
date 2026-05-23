from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import AdminDashboardStatsView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.users.urls')),
    path('api/memberships/', include('apps.memberships.urls')),
    path('api/payments/', include('apps.payments.urls')),
    path('api/classes/', include('apps.classes.urls')),
    path('api/attendance/', include('apps.attendance.urls')),
    path('api/equipments/', include('apps.equipments.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/dashboard/stats/', AdminDashboardStatsView.as_view(), name='dashboard_stats'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
