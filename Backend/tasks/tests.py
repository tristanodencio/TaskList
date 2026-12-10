from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class TaskApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="alice")

    def test_task_title_is_trimmed_by_api(self):
        response = self.client.post(
            "/api/tasks/",
            {"title": "  Write report  ", "user": self.user.id},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "Write report")

    def test_task_title_cannot_contain_only_whitespace(self):
        response = self.client.post(
            "/api/tasks/",
            {"title": "   ", "user": self.user.id},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("title", response.data)

    def test_toggle_endpoint_changes_completion_state(self):
        task = Task.objects.create(user=self.user, title="Write report")

        response = self.client.post(f"/api/tasks/{task.id}/toggle/")

        task.refresh_from_db()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(task.is_done)
