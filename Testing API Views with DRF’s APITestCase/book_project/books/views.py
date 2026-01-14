from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render
from .models import Book
from .serializers import BookSerializer
from .permissions import IsAdminOrReadOnly
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Book
from .serializers import BookSerializer


def home(request):
    return render(request, 'books/index.html')


class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]
from rest_framework.permissions import AllowAny

class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [AllowAny]  # remove authentication requirement temporarily
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

class BookListView(APIView):
    permission_classes = [IsAuthenticated]  # <-- enforce authentication

    def get(self, request):
        class BookViewSet(viewsets.ModelViewSet):
            queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]  # must add this!
