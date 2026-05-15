from django.db import models

# Create your models here.
class Task(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("running", "Running"),
        ("done", "Done"),
        ("failed", "Failed"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    task_type = models.CharField(
        max_length=50,
        default="manual"  # manual | scheduled | autonomous
    )

    result = models.TextField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Memory(models.Model):
    task = models.ForeignKey("Task", on_delete=models.CASCADE)
    key = models.CharField(max_length=255)
    value = models.TextField()
    importance = models.FloatField(default=1.0, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class LongTermMemory(models.Model):
    content = models.TextField()
    embedding_id = models.CharField(max_length=255, null=True, blank=True)
    importance = models.FloatField(default=1.0, null=True, blank=True)
    source_task_id = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)