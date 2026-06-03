from django.shortcuts import render
from rest_framework import viewsets, generics
from .permissions import IsOwnerOrEditorReadOnly
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import JournalEntry
from .serializers import JournalEntrySerializer, PublicJournalEntrySerializer

class JournalEntryViewSet(
    viewsets.ModelViewSet
):  
    serializer_class = JournalEntrySerializer
    permission_classes = [IsAuthenticated, IsOwnerOrEditorReadOnly]

    def get_queryset(self):
        if self.request.user.groups.filter(name='Editor').exists():
            return JournalEntry.objects.all()
        return JournalEntry.objects.filter(author=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PublicJournalEntryListView(generics.ListAPIView):
    serializer_class = PublicJournalEntrySerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        return JournalEntry.objects.filter(is_public=True)