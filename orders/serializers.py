from rest_framework import serializers
from .models import Order

class OrderSerializer(serializers.ModelSerializer):

      # Add related user fields
    user_name = serializers.CharField(source="user.user_name", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = Order
        fields = '__all__'
        read_only_fields = ('user','affiliate_earnings','partner_earnings','created_at')
