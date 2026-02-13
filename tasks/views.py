from rest_framework import viewsets
from rest_framework.exceptions import NotFound
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    filterset_fields = ["is_done", "priority"]
    search_fields = ["title", "description"]
    ordering_fields = ["due_date", "created_at"]

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def get_object(self):
        try:
            return super().get_object()
        except:
            raise NotFound("Task not found.")
