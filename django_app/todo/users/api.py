from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model

User = get_user_model()

@api_view(['POST'])
@permission_classes([AllowAny])
def telegram_auth(request):
    telegram_id = request.data.get('telegram_id')
    username = request.data.get('username')
    first_name = request.data.get('first_name')
    
    if not telegram_id:
        return Response({'error': 'Telegram ID required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        user = User.objects.get(telegram_id=telegram_id)
        created = False
    except User.DoesNotExist:
        user = User.objects.create_user(
            username=username or f"tg_{telegram_id}",
            telegram_id=telegram_id,
            telegram_username=username,
            first_name=first_name,
            password='telegram_auth'
        )
        created = True
    
    return Response({
        'id': user.id,
        'username': user.username,
        'telegram_id': user.telegram_id,
        'created': created
    })
