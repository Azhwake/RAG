from django.db import models
from documents.models import Document

class Chunk(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE)
    text = models.TextField()
    page = models.IntegerField(null=True)
    embedding_id = models.IntegerField(null=True, blank=True)  # pointer to vector DB row id
    created_at = models.DateTimeField(auto_now_add=True)
