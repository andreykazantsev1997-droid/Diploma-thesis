from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, viewsets, filters

from .models import Ad, Review
from .permissions import IsOwnerOrAdmin
from .serializers import AdSerializer, ReviewSerializer


class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.select_related("author").order_by("-created_at")
    serializer_class = AdSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdmin]
    filter_backends = [filters.SearchFilter]
    search_fields = ["title"]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class BaseReviewView(generics.GenericAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrAdmin]

    def get_queryset(self):
        ad_id = self.kwargs.get("ad_pk")
        return Review.objects.select_related("author", "ad").filter(ad_id=ad_id)


class ReviewListCreateAPIView(BaseReviewView, generics.ListCreateAPIView):
    def perform_create(self, serializer):
        ad = get_object_or_404(Ad, pk=self.kwargs.get("ad_pk"))
        serializer.save(author=self.request.user, ad=ad)


class ReviewRetrieveUpdateDestroyAPIView(
    BaseReviewView, generics.RetrieveUpdateDestroyAPIView
):
    pass
