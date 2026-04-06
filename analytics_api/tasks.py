from celery import shared_task
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from .models import APIUsage, Notification
import logging

logger = logging.getLogger(__name__)
User = get_user_model()


@shared_task
def send_welcome_email(user_id):
    """Send welcome email to new user"""
    try:
        user = User.objects.get(id=user_id)
        subject = f"Welcome to LMS Platform, {user.first_name or user.email}!"
        message = f"""
        Hello {user.first_name or user.email}!

        Thank you for joining our LMS Platform. Here's what you can do:

        ✅ Enroll in courses
        ✅ Track your learning progress
        ✅ Get personalized recommendations
        ✅ Earn certificates

        Get started now: http://localhost:8000/admin/

        Best regards,
        LMS Team
        """

        send_mail(
            subject,
            message,
            'noreply@lms-platform.com',
            [user.email],
            fail_silently=False,
        )

        # Create in-app notification
        Notification.objects.create(
            user=user,
            title="Welcome to LMS!",
            message="Welcome aboard! Check your email for getting started guide.",
            notification_type='success'
        )

        return f"Welcome email sent to {user.email}"
    except Exception as e:
        logger.error(f"Failed to send welcome email: {str(e)}")
        return f"Error: {str(e)}"


@shared_task
def send_daily_analytics_report():
    """Send daily analytics report to admins"""
    yesterday = timezone.now() - timedelta(days=1)
    today = timezone.now()

    # Get yesterday's stats
    new_users = User.objects.filter(date_joined__date=yesterday.date()).count()
    total_api_calls = APIUsage.objects.filter(timestamp__date=yesterday.date()).count()
    active_users = APIUsage.objects.filter(timestamp__date=yesterday.date()) \
        .values('user').distinct().count()

    # Get top endpoints
    top_endpoints = APIUsage.objects.filter(timestamp__date=yesterday.date()) \
        .values('endpoint') \
        .annotate(count=models.Count('id')) \
        .order_by('-count')[:5]

    # Get admin emails
    admin_emails = User.objects.filter(role='admin').values_list('email', flat=True)

    if not admin_emails:
        admin_emails = ['admin@example.com']

    subject = f"LMS Daily Analytics Report - {yesterday.date()}"

    message = f"""
    📊 Daily Analytics Report for {yesterday.date()}

    Key Metrics:
    ------------
    📈 New Users: {new_users}
    🔄 Total API Calls: {total_api_calls}
    👥 Active Users: {active_users}

    Top Endpoints:
    -------------
    """

    for endpoint in top_endpoints:
        message += f"  • {endpoint['endpoint']}: {endpoint['id']} calls\n"

    message += f"""

    Current Statistics:
    ------------------
    📊 Total Users: {User.objects.count()}
    🎯 Total API Calls (All Time): {APIUsage.objects.count()}

    View full dashboard: http://localhost:8000/api/

    Regards,
    LMS Analytics System
    """

    for email in admin_emails:
        send_mail(subject, message, 'analytics@lms-platform.com', [email])

    return f"Daily report sent to {len(admin_emails)} admins"


@shared_task
def send_bulk_notification(user_ids, title, message):
    """Send notification to multiple users"""
    users = User.objects.filter(id__in=user_ids)
    count = 0

    for user in users:
        Notification.objects.create(
            user=user,
            title=title,
            message=message,
            notification_type='info'
        )
        count += 1

    return f"Sent notification to {count} users"