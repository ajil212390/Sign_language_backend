from django.db import models
from django.contrib.auth.models import User
from lessons.models import Lesson


class UserProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    accuracy = models.FloatField()
    attempts = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.username} - {self.lesson.title}"
