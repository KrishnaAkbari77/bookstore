from django.db import models
from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver


# from django.core.validators import MinLengthValidator

# title = models.CharField(max_length=200, validators=[MinLengthValidator(3)])

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="books"
    )
    stock = models.PositiveIntegerField(default=0)
    
    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
    
# 1. Run after a book is saved or deleted
@receiver([post_save, post_delete], sender=Book)
def clear_book_cache(**kwargs):
    # 2. Remove the old list
    cache.delete("book_list")