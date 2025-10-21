from django.db import models
from django.contrib.auth.models import User


class Task(models.Model):
    CHOICES = [
        ('TO_DO', 'to_do'),
        ('IS_ACTIVE', 'is_active'),
        ('DONE', 'done'),
        ('CANCELED', 'canceled'),
    ]
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(choices=CHOICES)
    due_date = models.DateTimeField()
    is_completed = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.title}, user: {self.user.username}"