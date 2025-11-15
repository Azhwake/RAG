import fitz  # PyMuPDF
import numpy as np
from openai import OpenAI
from django.conf import settings
from .models import Document, DocumentChunk

client = OpenAI(api_key=settings.OPENAI_API_KEY)

# Read PDF text
def extract_text_from_pdf(path):
    text = ""
    doc = fitz.open(path)
    for page in doc:
        text += page.get_text()
    return text

# Split text into chunks
def split_into_chunks(text, chunk_size=500):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks

# Embed text
def embed_text(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding
