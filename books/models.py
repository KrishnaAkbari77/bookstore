from django.db import models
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