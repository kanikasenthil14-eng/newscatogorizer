from django.core.management.base import BaseCommand
from articles.models import get_collection

class Command(BaseCommand):
    help = 'Remove article_id field from all documents in the articles collection'

    def handle(self, *args, **kwargs):
        col = get_collection()
        
        # Count documents before
        total_docs = col.count_documents({})
        self.stdout.write(f"Found {total_docs} documents in the collection.")
        
        if total_docs == 0:
            self.stdout.write("No documents to update.")
            return
        
        # Remove article_id field from all documents
        result = col.update_many(
            {},  # Match all documents
            {"$unset": {"article_id": ""}}  # Remove article_id field
        )
        
        self.stdout.write(f"Updated {result.modified_count} documents.")
        self.stdout.write(self.style.SUCCESS("Successfully removed article_id field from all documents!"))