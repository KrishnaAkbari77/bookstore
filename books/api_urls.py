from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from .api_views import BookViewSet

# 1. The router makes all the book URLs
router = DefaultRouter()
router.register("books", BookViewSet)

# 2. Add the login URL for apps
urlpatterns = [
    path("token/", obtain_auth_token),
] + router.urls