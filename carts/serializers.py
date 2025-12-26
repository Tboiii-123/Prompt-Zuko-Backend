from rest_framework import serializers
from .models import Cart

class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ('user','items','updated_at')
        read_only_fields = ('user','updated_at')
