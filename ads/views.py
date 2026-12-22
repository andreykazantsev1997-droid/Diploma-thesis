from rest_framework import viewsets, permissions
from django.shortcuts import get_object_or_404
from .models import Ad, Review
from .serializers import AdSerializer, ReviewSerializer
from .permissions import IsOwnerOrAdmin
# Create your views here.

class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.select_related("author")
    serializer_class = AdSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdmin]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class ReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdmin]

    def get_queryset(self):
        ad_id = self.kwargs.get("ad_pk")
        return Review.objects.select_related("author", "ad").filter(ad_id=ad_id)

    def perform_create(self, serializer):
        ad = get_object_or_404(Ad, pk=self.kwargs.get("ad_pk"))
        serializer.save(author=self.request.user, ad=ad)