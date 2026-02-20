from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Quiz, Question, Choice, QuizResult
from .serializers import (
    QuizListSerializer,
    QuizDetailSerializer,
    QuizSubmitSerializer,
    QuizResultSerializer,
)


class QuizListView(generics.ListAPIView):
    """List quizzes. Filter by lesson using ?lesson=<id>"""
    serializer_class = QuizListSerializer

    def get_queryset(self):
        queryset = Quiz.objects.all()
        lesson_id = self.request.query_params.get('lesson')
        if lesson_id:
            queryset = queryset.filter(lesson_id=lesson_id)
        return queryset


class QuizDetailView(generics.RetrieveAPIView):
    """Get a single quiz with all questions and choices."""
    queryset = Quiz.objects.all()
    serializer_class = QuizDetailSerializer


class QuizSubmitView(APIView):
    """Submit quiz answers and get the score."""
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            quiz = Quiz.objects.get(pk=pk)
        except Quiz.DoesNotExist:
            return Response(
                {'error': 'Quiz not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = QuizSubmitSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        answers = serializer.validated_data['answers']
        correct = 0
        total = quiz.questions.count()

        for answer in answers:
            question_id = answer.get('question_id')
            choice_id = answer.get('choice_id')

            try:
                choice = Choice.objects.get(
                    id=choice_id,
                    question_id=question_id,
                    question__quiz=quiz
                )
                if choice.is_correct:
                    correct += 1
            except Choice.DoesNotExist:
                continue

        percentage = round((correct / total * 100), 2) if total > 0 else 0

        # Save the result
        result = QuizResult.objects.create(
            user=request.user,
            quiz=quiz,
            score=correct,
            total=total,
            percentage=percentage,
        )

        return Response({
            'score': correct,
            'total': total,
            'percentage': percentage,
            'message': f'You got {correct}/{total} correct!',
        })


class UserQuizResultsView(generics.ListAPIView):
    """Get all quiz results for the logged-in user."""
    serializer_class = QuizResultSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return QuizResult.objects.filter(user=self.request.user).order_by('-completed_at')
