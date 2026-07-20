from rest_framework import serializers
from django.contrib.auth.models import User
from .models import CustomUser

class RegisterSerializers(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta:
        model=CustomUser
        fields=["phone_number","bio","age","created_at","slug","username","email","password"]
        read_only_fields=["id","phone_number"]

    def create(self,validated_data):
        user=CustomUser.objects.create_user(username=validated_data["username"],email=validated_data["email"],password=validated_data["password"],phone_number=validated_data["phone_number"],bio=validated_data["bio"],age=validated_data["age"],created_at=validated_data["created_at"],slug=validated_data["slug"])
        return user