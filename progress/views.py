from rest_framework import generics
from .models import UserProgress
from .serializers import ProgressSerializer


class ProgressCreateView(generics.CreateAPIView):
    serializer_class = ProgressSerializer
