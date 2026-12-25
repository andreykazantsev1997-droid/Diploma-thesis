from rest_framework import serializers
from .models import Ad, Review


class ReviewSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(source="author.email", read_only=True)

    class Meta:
        model = Review
        fields = ["id", "text", "author", "author_email", "ad", "created_at"]
        read_only_fields = ("author", "ad", "created_at")


class AdSerializer(serializers.ModelSerializer):
    author_email = serializers.EmailField(source="author.email", read_only=True)

    class Meta:
        model = Ad
        fields = [
            "id",
            "title",
            "price",
            "description",
            "image",
            "author",
            "author_email",
            "created_at",
        ]
        read_only_fields = ("author", "created_at")
