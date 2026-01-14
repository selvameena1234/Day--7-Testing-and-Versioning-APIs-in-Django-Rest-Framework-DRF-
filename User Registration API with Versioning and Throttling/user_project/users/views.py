from django.shortcuts import render
from rest_framework import viewsets
from .models import User
from .serializers import UserSerializer


def home(request):
    return render(request, 'users/index.html')


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
