import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todo.settings')

app = Celery('todo')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.beat_schedule = {
    'check-due-tasks-every-5-minutes': {
        'task': 'todo.tasks.notifications.check_due_tasks',
        'schedule': 300.0,
    },
    'check-overdue-tasks-every-hour': {
        'task': 'todo.tasks.notifications.check_overdue_tasks',
        'schedule': 3600.0,
    },
}
