from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AdViewSet,
    ReviewListCreateAPIView,
    ReviewRetrieveUpdateDestroyAPIView,
)

router = DefaultRouter()
router.register("ads", AdViewSet, basename="ad")


urlpatterns = [
    path("", include(router.urls)),
    path(
        "ads/<int:ad_pk>/reviews/",
        ReviewListCreateAPIView.as_view(),
        name="review-list",
    ),
    path(
        "ads/<int:ad_pk>/reviews/<int:pk>/",
        ReviewRetrieveUpdateDestroyAPIView.as_view(),
        name="review-detail",
    ),
]
