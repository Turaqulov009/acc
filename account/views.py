from django.shortcuts import render
from .serializers import RegisterSerializers
from rest_framework import generics

# Create your views here.

class RegisterAPIView(generics.CreateAPIView):
    serializer_class=RegisterSerializers
