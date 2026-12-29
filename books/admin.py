from django.contrib import admin
from .models import Book, Category

admin.site.register(Category)

# 1. A button that works on many books at once
@admin.action(description="Mark as sold out")
def mark_sold_out(modeladmin, request, queryset):
    queryset.update(stock=0)

# 2. How the Book page looks
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "category", "price", "stock"]
    list_editable = ["price", "stock"]
    list_filter = ["category"]
    search_fields = ["title"]
    list_select_related = ["category"]
    list_per_page = 50
    readonly_fields = ["added_on"]
    actions = [mark_sold_out]