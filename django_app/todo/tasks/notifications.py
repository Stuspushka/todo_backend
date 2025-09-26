from celery import shared_task
from django.utils import timezone
from .models import Task
import requests
import os

@shared_task
def send_telegram_notification(chat_id: int, message: str):
    bot_token = os.getenv('TELEGRAM_BOT_TOKEN')
    if not bot_token:
        return
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': message,
        'parse_mode': 'HTML'
    }
    
    try:
        requests.post(url, json=payload, timeout=10)
    except requests.RequestException:
        pass

@shared_task
def check_due_tasks():
    now = timezone.now()
    upcoming_tasks = Task.objects.filter(
        due_date__gt=now,
        due_date__lte=now + timezone.timedelta(hours=1),
        status__in=['pending', 'in_progress'],
        user__telegram_id__isnull=False
    )
    
    for task in upcoming_tasks:
        message = f"⏰ Напоминание: {task.title}"
        send_telegram_notification.delay(task.user.telegram_id, message)
    
    return f"Sent {upcoming_tasks.count()} notifications"
