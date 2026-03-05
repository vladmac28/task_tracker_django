from rest_framework.test import APITestCase
from django.urls import reverse
from rest_framework import status
from apps.users.models import User

class TaskFlowTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="u@example.com", password="secret123", role="user")
        self.admin = User.objects.create_superuser(email="admin@example.com", password="secret123")

    def _token(self, email, password):
        r = self.client.post("/api/auth/token/", {"email": email, "password": password}, format="json")
        self.assertEqual(r.status_code, 200, r.content)
        return r.data["access"]

    def test_create_task_and_list(self):
        token = self._token("u@example.com", "secret123")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

        r = self.client.post("/api/tasks/", {"title": "Task 1", "description": "desc", "status": "todo"}, format="json")
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)

        r = self.client.get("/api/tasks/")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(len(r.data) >= 1)

    def test_admin_can_list_all(self):
        # create task as normal user
        token = self._token("u@example.com", "secret123")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        self.client.post("/api/tasks/", {"title": "User Task", "status": "todo"}, format="json")

        # admin list
        token2 = self._token("admin@example.com", "secret123")
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token2}")
        r = self.client.get("/api/tasks/")
        self.assertEqual(r.status_code, 200)
        self.assertTrue(len(r.data) >= 1)
