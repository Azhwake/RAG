from django.shortcuts import render, redirect
from .forms import DocumentForm
from .embedding_utils import extract_text_from_pdf, split_into_chunks
# from .embedding_utils import embed_text  # Commented out since we won't use OpenAI for now
from .models import DocumentChunk, Document


def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save()

            # Extract text and split into chunks (no embedding for now)
            file_path = doc.file.path
            text = extract_text_from_pdf(file_path)
            chunks = split_into_chunks(text)

            # Commented out the embedding part temporarily
            # for c in chunks:
            #     vector = embed_text(c)
            #     DocumentChunk.objects.create(
            #         document=doc,
            #         text=c,
            #         embedding=vector
            #     )

            # For now, we can just save the chunks as text (optional)
            for c in chunks:
                DocumentChunk.objects.create(
                    document=doc,
                    text=c,
                    embedding=None  # Placeholder
                )

            return redirect('/documents/')
    else:
        form = DocumentForm()

    return render(request, 'documents/upload.html', {'form': form})


def document_list(request):
    documents = Document.objects.all()
    return render(request, 'documents/document_list.html', {'documents': documents})
