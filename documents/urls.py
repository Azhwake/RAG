from django.urls import path
from .views import upload_document, document_list

urlpatterns = [
    path('', document_list, name='document_list'),
    path('upload/', upload_document, name='upload_document'),
]
