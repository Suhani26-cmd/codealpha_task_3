from django.db import models
from django.contrib.auth.models import User

class Project(models.Model):

    STATUS = (
        ('Planning', 'Planning'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    )

    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    description = models.TextField()

    color = models.CharField(max_length=20, default="#2563eb")

    start_date = models.DateField()

    due_date = models.DateField()

    status = models.CharField(max_length=30, choices=STATUS)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Board(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="boards"
    )

    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    
class Task(models.Model):

    STATUS = (
        ("To Do", "To Do"),
        ("In Progress", "In Progress"),
        ("Done", "Done"),
    )

    PRIORITY = (
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="tasks"
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="To Do"
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY,
        default="Medium"
    )

    due_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title