from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    # 1. Build the boxes from the Book model
    class Meta:
        model = Book
        fields = ["title", "price", "category", "stock"]

    # 2. Title rule
    def clean_title(self):
        title = self.cleaned_data["title"]
        if len(title) < 3:
            raise forms.ValidationError("Title must have at least 3 letters")
        return title

    # 3. Price rule
    def clean_price(self):
        price = self.cleaned_data["price"]
        if price <= 0:
            raise forms.ValidationError("Price must be more than 0")
        return price