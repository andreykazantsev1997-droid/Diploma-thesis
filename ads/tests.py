from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Ad

# Create your tests here.
User = get_user_model()


class AdsApiTestCase(APITestCase):
    def setUp(self):
        self.password = "StrongPass123!"
        self.owner = User.objects.create_user(
            email="owner@example.com",
            password=self.password,
        )
        self.other = User.objects.create_user(
            email="other@example.com",
            password=self.password,
        )
        self.list_url = reverse("ad-list")

    def _auth_as(self, user):
        res = self.client.post(
            reverse("token_obtain_pair"),
            {"email": user.email, "password": self.password},
            format="json",
        )
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {res.data['access']}")

    def test_anonymous_cannot_create_ad(self):
        res = self.client.post(
            self.list_url,
            {"title": "Стол", "price": 5000},
            format="json",
        )
        self.assertIn(
            res.status_code,
            (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN),
        )

    def test_other_user_cannot_delete_foreign_ad(self):
        ad = Ad.objects.create(title="Шкаф", price=3000, author=self.owner)
        self._auth_as(self.other)

        res = self.client.delete(reverse("ad-detail", args=[ad.pk]))
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)

    def test_pagination_page_size_4(self):
        for i in range(6):
            Ad.objects.create(
                title=f"Товар {i}", price=100 * (i + 1), author=self.owner
            )

        res = self.client.get(self.list_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["count"], 6)
        self.assertEqual(len(res.data["results"]), 4)

    def test_search_by_title(self):
        Ad.objects.create(title="Диван угловой", price=15000, author=self.owner)
        Ad.objects.create(title="Кресло", price=4000, author=self.owner)

        res = self.client.get(self.list_url, {"search": "Диван"})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["count"], 1)
        self.assertEqual(res.data["results"][0]["title"], "Диван угловой")

    def test_owner_can_update_own_ad_and_other_gets_403(self):
        ad = Ad.objects.create(title="Стол", price=2000, author=self.owner)
        url = reverse("ad-detail", args=[ad.pk])

        self._auth_as(self.other)
        forbidden = self.client.patch(url, {"price": 9999}, format="json")
        self.assertEqual(forbidden.status_code, status.HTTP_403_FORBIDDEN)

        self._auth_as(self.owner)
        updated = self.client.patch(url, {"price": 2500}, format="json")
        self.assertEqual(updated.status_code, status.HTTP_200_OK)
        self.assertEqual(updated.data["price"], 2500)

    def test_review_create_and_other_user_cannot_delete(self):
        ad = Ad.objects.create(title="Лампа", price=1200, author=self.owner)
        list_url = reverse("review-list", args=[ad.pk])

        self._auth_as(self.owner)
        created = self.client.post(
            list_url,
            {"text": "Отличное состояние"},
            format="json",
        )
        self.assertEqual(created.status_code, status.HTTP_201_CREATED)
        review_id = created.data["id"]

        self._auth_as(self.other)
        detail_url = reverse("review-detail", args=[ad.pk, review_id])
        deleted = self.client.delete(detail_url)
        self.assertEqual(deleted.status_code, status.HTTP_403_FORBIDDEN)
