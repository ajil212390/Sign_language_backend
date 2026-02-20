from django.urls import path
from .views import QuizListView, QuizDetailView, QuizSubmitView, UserQuizResultsView

urlpatterns = [
    path('', QuizListView.as_view()),
    path('<int:pk>/', QuizDetailView.as_view()),
    path('<int:pk>/submit/', QuizSubmitView.as_view()),
    path('my-results/', UserQuizResultsView.as_view()),
]
