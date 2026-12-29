from django.urls import path
from . import views

app_name = "books"

urlpatterns = [
    path("",views.home,name="home"),
    path("books/<int:book_id>/",views.book_detail,name="detail"),
    path("api/books/", views.book_api, name="api"),
    path("books/add/", views.add_book, name="add"),
    path("books/<int:book_id>/edit/", views.edit_book, name="edit"),
]

