from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase


class RegisterAPITest(APITestCase):
    def setUp(self):
        self.url = reverse("api:api_register")
        self.payload = {
            "username": "newuser",
            "password1": "Str0ng-pass-123",
            "password2": "Str0ng-pass-123",
        }

    def test_register_creates_user_and_returns_token(self):
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(username="newuser")
        self.assertEqual(response.data["token"], Token.objects.get(user=user).key)

    def test_token_from_register_authenticates(self):
        token = self.client.post(self.url, self.payload, format="json").data["token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        response = self.client.post(reverse("api:api_logout"))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_mismatched_passwords_rejected(self):
        self.payload["password2"] = "different-pass-456"
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("password2", response.data)
        self.assertFalse(User.objects.filter(username="newuser").exists())

    def test_duplicate_username_rejected(self):
        User.objects.create_user(username="newuser", password="whatever-123")
        response = self.client.post(self.url, self.payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("username", response.data)
