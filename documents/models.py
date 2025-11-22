from django.db import models
from django.conf import settings 
from django.contrib.auth.models import User

class Document(models.Model):
    uploader = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    file = models.FileField(upload_to='docs/')
    title = models.CharField(max_length=512, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=32, default='uploaded')  # uploaded | processing | ready | failed
    pages = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title or f"Doc {self.id}"
    
class DocumentChunk(models.Model):
    document = models.ForeignKey('Document', on_delete=models.CASCADE)
    text = models.TextField()
    embedding = models.JSONField()

