from django.urls import path
from .views import AnalyticsSummaryView, DailyUsageView, NotificationView, dashboard_view

urlpatterns = [
    path('', dashboard_view, name='dashboard'),  # This handles /api/
    path('analytics/summary', AnalyticsSummaryView.as_view(), name='analytics-summary'),
    path('analytics/usage-daily', DailyUsageView.as_view(), name='daily-usage'),
    path('notifications/', NotificationView.as_view(), name='notifications'),
]