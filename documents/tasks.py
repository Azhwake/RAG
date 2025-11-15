from celery import shared_task
import fitz  # PyMuPDF
from .models import Document
from vectorstore.models import Chunk
from django.conf import settings

@shared_task
def process_document(document_id):
    doc = Document.objects.get(pk=document_id)
    doc.status = 'processing'
    doc.save()
    path = doc.file.path
    try:
        pdf = fitz.open(path)
        for i in range(len(pdf)):
            page = pdf.load_page(i)
            text = page.get_text("text")
            # basic cleanup/truncate if needed
            if text.strip():
                Chunk.objects.create(document=doc, page=i+1, text=text)
        doc.status = 'ready'
        doc.save()
        return {'status':'ok', 'pages': len(pdf)}
    except Exception as e:
        doc.status = 'failed'
        doc.save()
        return {'status':'error', 'error': str(e)}
