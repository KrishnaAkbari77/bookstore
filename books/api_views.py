from rest_framework import filters, viewsets
from .models import Book
from .serializers import BookSerializer

# a complete API
class BookViewSet(viewsets.ModelViewSet):

    queryset = Book.objects.select_related("category").order_by("id")

    serializer_class = BookSerializer

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "category__name"]
    ordering_fields = ["price", "title"]