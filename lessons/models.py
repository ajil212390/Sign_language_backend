from django.db import models


class Lesson(models.Model):
    CATEGORY_CHOICES = [
        ('alphabet', 'Alphabet'),
        ('number', 'Number'),
        ('word', 'Word'),
        ('sentence', 'Sentence'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]

    title = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    description = models.TextField()
    image = models.ImageField(upload_to='lessons/images/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='lessons/thumbnails/', blank=True, null=True)
    video = models.FileField(upload_to='lessons/videos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
