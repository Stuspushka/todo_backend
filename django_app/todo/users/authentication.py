from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from django.contrib.auth import get_user_model

User = get_user_model()

class TelegramAuthentication(BaseAuthentication):
    def authenticate(self, request):
        telegram_id = request.META.get('HTTP_X_TELEGRAM_ID')
        if not telegram_id:
            return None
        try:
            user = User.objects.get(telegram_id=telegram_id)
            return (user, None)
        except User.DoesNotExist:
            raise AuthenticationFailed('User not found')
