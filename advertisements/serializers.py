from django.contrib.auth.models import User
from django.template.context_processors import request
from rest_framework import serializers

from advertisements.models import Advertisement

MAX_ADV_COUNT = 10

class UserSerializer(serializers.ModelSerializer):
    """Serializer для пользователя."""

    class Meta:
        model = User
        fields = ('id', 'username', 'first_name',
                  'last_name',)


class AdvertisementSerializer(serializers.ModelSerializer):
    """Serializer для объявления."""

    creator = UserSerializer(
        read_only=True,
    )

    class Meta:
        model = Advertisement
        fields = ('id', 'title', 'description', 'creator',
                  'status', 'created_at', )

    def create(self, validated_data):
        """Метод для создания"""

        # Простановка значения поля создатель по-умолчанию.
        # Текущий пользователь является создателем объявления
        # изменить или переопределить его через API нельзя.
        # обратите внимание на `context` – он выставляется автоматически
        # через методы ViewSet.
        # само поле при этом объявляется как `read_only=True`
        validated_data["creator"] = self.context["request"].user
        return super().create(validated_data)

    def validate(self, data):
        """Метод для валидации. Вызывается при создании и обновлении."""
        # TODO: добавьте требуемую валидацию
        creator = self.context["request"].user if not self.instance else self.instance.user
        status = data.get("status", 'OPEN')
        if status == 'OPEN':
            opened_advertisements_count = Advertisement.objects.filter(creator=creator, status=status).count()
            if opened_advertisements_count >= MAX_ADV_COUNT:
                raise serializers.ValidationError("Лимит в 10 открытых объявлений достигнут")
        return data
