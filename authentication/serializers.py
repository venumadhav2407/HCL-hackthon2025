from rest_framework import serializers
from .models import Customer
import bcrypt

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Customer
        fields = ['email', 'username', 'password', 'role']

    def create(self, validated_data):
        # Hash the password before saving
        password = validated_data.pop('password')
        hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        customer = Customer.objects.create(password=hashed_pw, **validated_data)
        return customer
    
    

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)