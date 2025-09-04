from rest_framework import generics, filters
from .models import Note
from .serializers import NoteSerializer
from django_filters.rest_framework import DjangoFilterBackend

class NoteListCreateView(generics.ListCreateAPIView):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['subject']
    search_fields = ['subject', 'title', 'content']
