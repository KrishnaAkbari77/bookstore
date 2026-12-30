from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    # Which fields go in the JSON
    class Meta:
        model = Book
        fields = ["id", "title", "price", "stock", "category", "category_name"]

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be more than 0")
        return value
        
    # 1. Same title rule as the form
    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Title must have at least 3 letters")
        return value