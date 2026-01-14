from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, home

router = DefaultRouter()
router.register(r'v1/users', UserViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('', include(router.urls)),
]
