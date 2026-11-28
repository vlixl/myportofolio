from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from main.models import Achievement, Project


class TokenAuthAPITest(APITestCase):
    """The mobile app authenticates with `Authorization: Token <key>`, not sessions."""

    def setUp(self):
        self.owner = User.objects.create_superuser(
            username="owner", password="test-password", email="owner@example.com",
        )
        self.visitor = User.objects.create_user(username="visitor", password="test-password")
        self.project = Project.objects.create(
            title="Portfolio", description="My website", tech_stack="Django",
        )
        self.achievement = Achievement.objects.create(
            award="1st Place", award_label="Winner", category="Math",
            month=5, year=2025, description="Won a contest",
        )

    def use_token(self, user):
        token, _ = Token.objects.get_or_create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

    def test_owner_token_can_create_project(self):
        self.use_token(self.owner)
        response = self.client.post(reverse("api:project-list"), {
            "title": "From mobile", "description": "Made in Flutter",
            "tech_stack": "Dart", "project_url": "", "project_image_url": "",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_owner_token_can_create_achievement(self):
        self.use_token(self.owner)
        response = self.client.post(reverse("api:achievement-list"), {
            "award": "Gold", "award_label": "Medal", "category": "Science",
            "month": 3, "year": 2026, "description": "From mobile",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_visitor_token_can_star_project_and_achievement(self):
        self.use_token(self.visitor)
        response = self.client.post(reverse("api:project-star", args=[self.project.id]))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["is_starred"])

        response = self.client.post(
            reverse("api:achievement-star", args=[self.achievement.id]),
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["is_starred"])

    def test_visitor_token_still_cannot_create_project(self):
        self.use_token(self.visitor)
        response = self.client.post(reverse("api:project-list"), {
            "title": "Nope", "description": "x", "tech_stack": "x",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_invalid_token_rejected(self):
        # SessionAuthentication is listed first, so DRF answers 403 rather than 401
        self.client.credentials(HTTP_AUTHORIZATION="Token not-a-real-token")
        response = self.client.get(reverse("api:project-list"))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
