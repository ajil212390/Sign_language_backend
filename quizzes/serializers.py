from rest_framework import serializers
from .models import Quiz, Question, Choice, QuizResult


class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'text']
        # NOTE: is_correct is NOT exposed to prevent cheating


class QuestionSerializer(serializers.ModelSerializer):
    choices = ChoiceSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'text', 'order', 'choices']


class QuizListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for listing quizzes."""
    question_count = serializers.SerializerMethodField()

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'lesson', 'difficulty', 'question_count', 'created_at']

    def get_question_count(self, obj):
        return obj.questions.count()


class QuizDetailSerializer(serializers.ModelSerializer):
    """Full serializer with all questions and choices."""
    questions = QuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'lesson', 'difficulty', 'questions', 'created_at']


class QuizSubmitSerializer(serializers.Serializer):
    """Serializer for submitting quiz answers."""
    # Format: [{"question_id": 1, "choice_id": 3}, ...]
    answers = serializers.ListField(
        child=serializers.DictField(
            child=serializers.IntegerField()
        )
    )


class QuizResultSerializer(serializers.ModelSerializer):
    quiz_title = serializers.CharField(source='quiz.title', read_only=True)

    class Meta:
        model = QuizResult
        fields = ['id', 'quiz', 'quiz_title', 'score', 'total', 'percentage', 'completed_at']
