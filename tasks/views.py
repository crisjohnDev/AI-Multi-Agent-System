from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer
from .worker import test_task, process_task

class CreateTaskView(APIView):

    def post(self, request):

        title = request.data.get("title")
        description = request.data.get("description")

        if not title or not description:
            return Response(
                {"error": "title and description are required"},
                status=400
            )

        task = Task.objects.create(
            title=title,
            description=description
        )

        process_task.delay(task.id)

        return Response(TaskSerializer(task).data)
    
def dashboard(request):
    tasks = Task.objects.all().order_by("-created_at")
    return render(request, "tasks/dashboard.html", {"tasks": tasks})