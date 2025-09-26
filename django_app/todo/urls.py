from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from todo.tasks.api import TaskViewSet, CategoryViewSet
from todo.users.api import telegram_auth

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/users/telegram-auth/', telegram_auth, name='telegram-auth'),
]
