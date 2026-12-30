import pytest
from django import forms
from books.forms import BookForm

# 1. Run the same test with many bad prices
@pytest.mark.parametrize("price", [0, -5])
def test_bad_price_is_rejected(price):
    form = BookForm()
    form.cleaned_data = {"price": price}
    # 2. Expect an error
    with pytest.raises(forms.ValidationError):
        form.clean_price()