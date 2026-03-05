from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    created_by = serializers.IntegerField(read_only=True)

    class Meta:
        model = Task
        fields = ("id", "title", "description", "status", "created_by", "assignee", "created_at", "updated_at")

    def validate_title(self, value: str):
        if not value.strip():
            raise serializers.ValidationError("Title cannot be empty")
        return value
