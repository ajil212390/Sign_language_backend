from django.urls import path
from . import views

app_name = 'panel'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('lessons/', views.lessons_list, name='lessons'),
    path('lessons/add/', views.lesson_add, name='lesson_add'),
    path('lessons/<int:pk>/', views.lesson_detail, name='lesson_detail'),
    path('quizzes/', views.quizzes_list, name='quizzes'),
    path('quizzes/add/', views.quiz_add, name='quiz_add'),
    path('quizzes/<int:pk>/', views.quiz_detail, name='quiz_detail'),
    path('results/', views.results_list, name='results'),
    path('users/', views.users_list, name='users'),
]
