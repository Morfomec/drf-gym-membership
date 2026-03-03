from django.shortcuts import render

from rest_framework.generics import CreateAPIView, ListAPIView
from .serializers import RegisterSerializer
from .models import User
from users.permissions import IsOwner
from rest_framework.permissions import IsAuthenticated


# Create your views here.


class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer


class UserListView(ListAPIView):
    queryset = User.objects.filter(role='MEMBER')
    serializer_class = RegisterSerializer
    permissions_classes = [IsAuthenticated, IsOwner]
