from rest_framework import serializers
from .models import UserProgress


class ProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProgress
        fields = '__all__'
