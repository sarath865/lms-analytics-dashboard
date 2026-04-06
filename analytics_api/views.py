from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count
from django.db.models.functions import TruncDate
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import render
from .models import User, APIUsage
from .serializers import NotificationSerializer


# Dashboard view - this was missing
def dashboard_view(request):
    return render(request, 'dashboard.html')


class AnalyticsSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        total_users = User.objects.count()

        last_30_days = timezone.now() - timedelta(days=30)
        total_requests = APIUsage.objects.filter(timestamp__gte=last_30_days).count()

        top_users = APIUsage.objects.filter(timestamp__gte=last_30_days) \
            .values('user__email') \
            .annotate(requests=Count('id')) \
            .order_by('-requests')[:5]

        plan_distribution = User.objects.values('subscription_plan__name') \
            .annotate(count=Count('id')) \
            .order_by('-count')

        return Response({
            "total_users": total_users,
            "total_requests": total_requests,
            "top_users": [
                {"user": item['user__email'], "requests": item['requests']}
                for item in top_users
            ],
            "plan_distribution": {
                item['subscription_plan__name'] or 'No Plan': item['count']
                for item in plan_distribution
            }
        })


class DailyUsageView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        last_7_days = timezone.now() - timedelta(days=7)

        daily_usage = APIUsage.objects.filter(timestamp__gte=last_7_days) \
            .annotate(date=TruncDate('timestamp')) \
            .values('date') \
            .annotate(requests=Count('id')) \
            .order_by('date')

        return Response([
            {"date": item['date'].isoformat(), "requests": item['requests']}
            for item in daily_usage
        ])


class NotificationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        notifications = request.user.notifications.all()[:50]
        serializer = NotificationSerializer(notifications, many=True)
        return Response(serializer.data)

    def post(self, request):
        notification_id = request.data.get('notification_id')
        try:
            notification = request.user.notifications.get(id=notification_id)
            notification.is_read = True
            notification.save()
            return Response({"status": "marked as read"})
        except:
            return Response({"error": "Notification not found"}, status=404)
