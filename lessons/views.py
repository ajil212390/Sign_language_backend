from rest_framework import generics
from .models import Lesson
from .serializers import LessonSerializer


class LessonListView(generics.ListAPIView):
    """Only return published lessons to the app."""
    queryset = Lesson.objects.filter(status='published')
    serializer_class = LessonSerializer
