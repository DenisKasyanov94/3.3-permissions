from django.contrib.auth.models import User
from rest_framework import serializers


from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from advertisements.models import Advertisement


class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name')


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""

    creator = UserSerializer(read_only=True)

    class Meta:
        model = Advertisement
        fields = (
            'id',
            'title',
            'description',
            'creator',
            'status',
            'created_at',
            'updated_at',
        )

    def create(self, validated_data):
        """Метод для создания"""
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """Метод для валидации. Вызывается при создании и обновлении."""

        user = self.context["request"].user

        # Если создаём или обновляем статус на OPEN
        new_status = data.get('status')

        # При создании - просто проверяем, если статус OPEN
        if self.instance is None:
            if new_status == 'OPEN':
                open_ads = Advertisement.objects.filter(creator=user, status='OPEN').count()
                if open_ads >= 10:
                    raise ValidationError("Нельзя иметь больше 10 открытых объявлений.")

        # При обновлении существующего объявления
        elif self.instance.status != 'OPEN' and new_status == 'OPEN':
            open_ads = Advertisement.objects.filter(creator=user, status='OPEN').count()
            if open_ads >= 10:
                raise ValidationError("Нельзя иметь больше 10 открытых объявлений.")

        return data
