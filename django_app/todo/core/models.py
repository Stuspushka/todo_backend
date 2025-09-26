from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from ..utils.snowflake import snowflake

class SnowflakeModel(models.Model):
    id = models.BigIntegerField(primary_key=True, editable=False, unique=True)
    
    class Meta:
        abstract = True
    
    def save(self, *args, **kwargs):
        if not self.id:
            self.id = snowflake.generate_id()
        super().save(*args, **kwargs)

class User(AbstractUser, SnowflakeModel):
    telegram_id = models.BigIntegerField(unique=True, null=True, blank=True)
    telegram_username = models.CharField(max_length=255, null=True, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.telegram_id})"

class Category(SnowflakeModel):
    name = models.CharField(max_length=255)
    color = models.CharField(max_length=7, default="#007bff")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='categories')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['name', 'user']
        verbose_name_plural = "Categories"
    
    def __str__(self):
        return self.name

class Task(SnowflakeModel):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    due_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks')
    
    def __str__(self):
        return f"{self.title} ({self.status})"
    
    @property
    def is_overdue(self):
        if self.due_date and self.status not in ['completed', 'cancelled']:
            return timezone.now() > self.due_date
        return False
