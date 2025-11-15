from django.shortcuts import render, redirect
from .forms import DocumentForm
from .embedding_utils import extract_text_from_pdf, split_into_chunks, embed_text
from .embedding_utils import extract_text_from_pdf, split_into_chunks
from .models import DocumentChunk
from .models import Document


def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/documents/')
    else:
        form = DocumentForm()

    return render(request, 'documents/upload.html', {'form': form})


def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save()

            # Extract & embed
            file_path = doc.file.path
            text = extract_text_from_pdf(file_path)
            chunks = split_into_chunks(text)

            for c in chunks:
                vector = embed_text(c)
                DocumentChunk.objects.create(
                    document=doc,
                    text=c,
                    embedding=vector
                )

            return redirect('/documents/')
    else:
        form = DocumentForm()

    return render(request, 'documents/upload.html', {'form': form})

def document_list(request):
    documents = Document.objects.all()
    return render(request, 'documents/document_list.html', {'documents': documents})
