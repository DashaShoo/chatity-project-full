from rest_framework import serializers
from .models import Campaign

class CampaignSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%d.%m.%Y %H:%M", read_only=True)
    
    class Meta:
        model = Campaign
        fields = ['id', 'title', 'description', 'image', 'goal', 'collected', 'created_at', 'is_active']

class CampaignInputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campaign
        fields = ['title', 'description', 'image', 'goal']
    
    def validate(self, data):
        # Простая валидация для отладки
        if 'image' not in data:
            data['image'] = "https://via.placeholder.com/400x300"
        return data
    
    def create(self, validated_data):
        # Простое создание объекта
        return Campaign.objects.create(**validated_data)

class DonationSerializer(serializers.Serializer):
    amount = serializers.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        min_value=1,
        error_messages={
            'min_value': 'Минимальная сумма пожертвования: 1 ₽',
            'invalid': 'Введите корректную сумму',
            'max_digits': 'Сумма слишком большая'
        }
    )