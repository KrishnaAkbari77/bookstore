import pytest
from rest_framework.test import APIClient
from accounts.models import User
from books.models import Category

# 1. Logged in admin client
@pytest.fixture
def client(db):
    client = APIClient()
    client.force_authenticate(User.objects.create_superuser("boss", "", "pass"))
    return client

# 2. Short title must fail in the API too
def test_api_rejects_short_title(client):
    tech = Category.objects.create(name="Tech")
    data = {"title": "ab", "price": 100, "stock": 1, "category": tech.id}
    res = client.post("/api/v1/books/", data)
    assert res.status_code == 400