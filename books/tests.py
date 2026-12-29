from django.contrib.auth.models import Permission
from django.core import mail
from django.test import TestCase
from django.urls import reverse
from accounts.models import User
from .forms import BookForm
from .models import Book, Category

class BookTests(TestCase):
    # 1. Runs before every test
    def setUp(self):
        self.tech = Category.objects.create(name="Tech")
        self.book = Book.objects.create(title="Python Basics", price=350, category=self.tech, stock=10)
        self.user = User.objects.create_user("asha", "asha@example.com", "Blue-Tiger-92")

    # 2. Website page
    def test_home_shows_book(self):
        response = self.client.get(reverse("books:home"))
        self.assertContains(response, "Python Basics")

    # 3. Form rule
    def test_negative_price_is_rejected(self):
        form = BookForm({"title": "Bad", "price": -5, "category": self.tech.id, "stock": 1})
        self.assertIn("price", form.errors)

    # 4. Permission
    def test_user_without_permission_gets_403(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("books:add"))
        self.assertEqual(response.status_code, 403)

    # 5. API
    def test_api_adds_book(self):
        self.user.user_permissions.add(Permission.objects.get(codename="add_book"))
        self.client.force_login(self.user)
        data = {"title": "DRF Guide", "price": 500, "stock": 5, "category": self.tech.id}
        response = self.client.post("/api/v1/books/", data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Book.objects.count(), 2)

    # 6. Signal
    def test_welcome_email_is_sent(self):
        self.assertEqual(len(mail.outbox), 1)