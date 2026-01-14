from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Book
from datetime import date


class BookAPITestCase(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='user', password='password'
        )
        self.admin = User.objects.create_superuser(
            username='admin', password='admin123'
        )
        self.book = Book.objects.create(
            title='Django',
            author='Author',
            published_date=date.today()
        )

    # GET all books
    def test_get_books(self):
        self.client.login(username='user', password='password')
        response = self.client.get('/api/books/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # GET single book
    def test_get_single_book(self):
        self.client.login(username='user', password='password')
        response = self.client.get(f'/api/books/{self.book.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # POST create book
    def test_create_book(self):
        self.client.login(username='user', password='password')
        data = {
            'title': 'REST',
            'author': 'DRF',
            'published_date': '2024-01-01'
        }
        response = self.client.post('/api/books/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    # PUT update book
    def test_update_book(self):
        self.client.login(username='user', password='password')
        data = {
            'title': 'Updated Book',
            'author': 'Updated',
            'published_date': '2024-01-01'
        }
        response = self.client.put(f'/api/books/{self.book.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    # DELETE book (Admin only)
    def test_delete_book_admin(self):
        self.client.login(username='admin', password='admin123')
        response = self.client.delete(f'/api/books/{self.book.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    # DELETE book (Non-admin)
    def test_delete_book_non_admin(self):
        self.client.login(username='user', password='password')
        response = self.client.delete(f'/api/books/{self.book.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    # Unauthenticated access
    def test_unauthenticated_access(self):
        response = self.client.get('/api/books/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
