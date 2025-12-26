from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    ref = serializers.CharField(write_only=True, required=False, allow_null=True)

    class Meta:
        model = User
        fields = ('id','user_name','email','password','ref')

    def create(self, validated_data):
        ref = validated_data.pop('ref', None)
        user = User(user_name=validated_data['user_name'], email=validated_data['email'])
        user.set_password(validated_data['password'])
        if ref:
            user.referred_by = ref
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id','user_name','email','referral_code','referred_by','is_affiliate','is_partner','created_at')
