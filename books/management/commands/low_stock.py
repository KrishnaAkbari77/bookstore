from django.core.management.base import BaseCommand
from books.models import Book

class Command(BaseCommand):
    help = "Show books that are almost finished"

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int, default=5)

    def handle(self, *args, **options):
        books = Book.objects.filter(stock__lt=options["limit"])
        for book in books:
            self.stdout.write(f"{book.title}: {book.stock} left")
        self.stdout.write(self.style.SUCCESS(f"{books.count()} books need stock"))