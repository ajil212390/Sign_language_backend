from django.urls import path
from .views import ProgressCreateView

urlpatterns = [
    path('add/', ProgressCreateView.as_view()),
]
