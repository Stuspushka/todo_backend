from rest_framework import serializers
from .models import Task, Category

class CategorySerializer(serializers.ModelSerializer):
    tasks_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'color', 'created_at', 'tasks_count']
    
    def get_tasks_count(self, obj):
        return obj.tasks.count()

class TaskSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    
    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'status', 'due_date',
            'created_at', 'updated_at', 'category', 'category_id'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        user_telegram_id = self.context['request'].data.get('user_telegram_id')
        if user_telegram_id:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            user = User.objects.get(telegram_id=user_telegram_id)
            validated_data['user'] = user
        return super().create(validated_data)
