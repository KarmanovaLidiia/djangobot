# bot/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import TelegramUser
from .serializers import TelegramUserSerializer


@api_view(["POST"])
def register_user(request):
    """
    Ждём JSON:
    {
      "user_id": 123456789,
      "username": "lida"
    }
    """
    data = request.data or {}
    user_id = data.get("user_id")
    if user_id is None:
        return Response(
            {"detail": "user_id is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    username = data.get("username", "")
    user, created = TelegramUser.objects.get_or_create(
        user_id=user_id,
        defaults={"username": username},
    )
    serializer = TelegramUserSerializer(user)
    if created:
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def get_user_info(request, user_id: int):
    """
    GET /api/user/<user_id>/
    Вернёт JSON с данными TelegramUser по Telegram ID.
    """
    try:
        user = TelegramUser.objects.get(user_id=user_id)
    except TelegramUser.DoesNotExist:
        return Response(
            {"message": "User not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = TelegramUserSerializer(user)
    return Response(serializer.data, status=status.HTTP_200_OK)
