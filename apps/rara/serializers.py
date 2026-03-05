from rest_framework import serializers
from django.utils import timezone
from .models import Todo


class TodoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Todo
        fields = '__all__'
        read_only_fields = ('id', 'created_at', 'updated_at')

    # Валидация title
    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Название должно быть минимум 3 символа.")
        return value

    # Валидация due_date
    def validate_due_date(self, value):
        if value and value < timezone.now():
            raise serializers.ValidationError("Дедлайн не может быть в прошлом.")
        return value