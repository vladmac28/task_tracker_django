from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Task
from .serializers import TaskSerializer
from .permissions import IsAdminOrOwner

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwner]

    def get_queryset(self):
        user = self.request.user
        if getattr(user, "role", None) == "admin" or getattr(user, "is_superuser", False):
            return Task.objects.all().order_by("-id")
        # показываем задачи, которые создал пользователь или где он назначен исполнителем
        return Task.objects.filter(created_by=user).order_by("-id") | Task.objects.filter(assignee=user).order_by("-id")

    def perform_create(self, serializer):
        task = serializer.save(created_by=self.request.user)
        self._broadcast("task_created", task)

    def perform_update(self, serializer):
        task = serializer.save()
        self._broadcast("task_updated", task)

    def perform_destroy(self, instance):
        task_id = instance.id
        instance.delete()
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)("tasks", {"type": "event", "event": {"type": "task_deleted", "task_id": task_id}})

    def _broadcast(self, event_type: str, task: Task):
        channel_layer = get_channel_layer()
        payload = {
            "type": event_type,
            "task": {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "created_by": task.created_by_id,
                "assignee": task.assignee_id,
            }
        }
        async_to_sync(channel_layer.group_send)("tasks", {"type": "event", "event": payload})
