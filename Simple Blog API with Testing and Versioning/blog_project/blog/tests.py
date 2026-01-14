from rest_framework.test import APITestCase
from rest_framework import status
from blog.models import BlogPost

class BlogPostAPITestCase(APITestCase):

    def test_create_blogpost(self):
        data = {
            'title': 'Test Post',
            'content': 'Test content',
            'author': 'Author'
        }
        response = self.client.post('/v1/blogposts/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_blogposts(self):
        BlogPost.objects.create(
            title='Test Post',
            content='Content',
            author='Author'
        )
        response = self.client.get('/v1/blogposts/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
