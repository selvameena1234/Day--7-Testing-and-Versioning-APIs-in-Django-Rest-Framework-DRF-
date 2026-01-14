from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BlogPostViewSet, home

router = DefaultRouter()
router.register(r'v1/blogposts', BlogPostViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('', include(router.urls)),
]
