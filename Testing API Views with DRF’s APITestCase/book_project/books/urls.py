from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, home

# DRF router automatically generates CRUD URLs for BookViewSet
router = DefaultRouter()
router.register(r'books', BookViewSet, basename='books')

# URL patterns
urlpatterns = [
    path('', home, name='home'),          # Template view
    path('api/', include(router.urls)),   # API endpoints (list, create, retrieve, update, delete)
]
