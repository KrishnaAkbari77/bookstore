"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("",include("books.urls")),
    path("api/v1/", include("books.api_urls")),
]


# $login = @{username="jungkook"; password="Jeonjungkook@97"}
# $r = Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/v1/token/" -Body $login

# $book = @{title="DRF Guide"; price=500; stock=5; category=1}
# Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/v1/books/" -Headers @{Authorization="Token $($r.token)"} -Body $book
