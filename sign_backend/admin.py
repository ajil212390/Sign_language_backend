from django.contrib import admin
from django.urls import path
from django.template.response import TemplateResponse
from django.contrib.auth.models import User
from lessons.models import Lesson
from quizzes.models import Quiz, QuizResult
from progress.models import UserProgress


class SignLanguageAdminSite(admin.AdminSite):
    site_header = 'Sign Language Admin'
    site_title = 'Sign Language Admin Portal'
    index_title = 'Dashboard'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('dashboard/', self.admin_view(self.dashboard_view), name='dashboard'),
            path('pages/lessons/', self.admin_view(self.lessons_page_view), name='lessons_page'),
            path('pages/quizzes/', self.admin_view(self.quizzes_page_view), name='quizzes_page'),
        ]
        return custom_urls + urls

    def dashboard_view(self, request):
        total_users = User.objects.count()
        total_lessons = Lesson.objects.count()
        published_lessons = Lesson.objects.filter(status='published').count()
        draft_lessons = Lesson.objects.filter(status='draft').count()
        total_quizzes = Quiz.objects.count()
        total_quiz_results = QuizResult.objects.count()

        from django.db.models import Avg
        avg_score = QuizResult.objects.aggregate(avg=Avg('percentage'))['avg'] or 0

        recent_users = User.objects.order_by('-date_joined')[:5]
        recent_results = QuizResult.objects.select_related('user', 'quiz').order_by('-completed_at')[:10]

        categories = {}
        for choice in Lesson.CATEGORY_CHOICES:
            categories[choice[1]] = Lesson.objects.filter(category=choice[0]).count()

        difficulties = {}
        for choice in Quiz.DIFFICULTY_CHOICES:
            difficulties[choice[1]] = Quiz.objects.filter(difficulty=choice[0]).count()

        context = {
            **self.each_context(request),
            'total_users': total_users,
            'total_lessons': total_lessons,
            'published_lessons': published_lessons,
            'draft_lessons': draft_lessons,
            'total_quizzes': total_quizzes,
            'total_quiz_results': total_quiz_results,
            'avg_score': round(avg_score, 1),
            'recent_users': recent_users,
            'recent_results': recent_results,
            'categories': categories,
            'difficulties': difficulties,
        }
        return TemplateResponse(request, 'admin/dashboard.html', context)

    def lessons_page_view(self, request):
        lessons = Lesson.objects.all().order_by('-created_at')

        current_category = request.GET.get('category', '')
        current_status = request.GET.get('status', '')

        if current_category:
            lessons = lessons.filter(category=current_category)
        if current_status:
            lessons = lessons.filter(status=current_status)

        context = {
            **self.each_context(request),
            'lessons': lessons,
            'total': Lesson.objects.count(),
            'published': Lesson.objects.filter(status='published').count(),
            'drafts': Lesson.objects.filter(status='draft').count(),
            'current_category': current_category,
            'current_status': current_status,
        }
        return TemplateResponse(request, 'admin/lessons_page.html', context)

    def quizzes_page_view(self, request):
        quizzes = Quiz.objects.select_related('lesson').prefetch_related('questions', 'results').all().order_by('-created_at')

        current_difficulty = request.GET.get('difficulty', '')
        if current_difficulty:
            quizzes = quizzes.filter(difficulty=current_difficulty)

        context = {
            **self.each_context(request),
            'quizzes': quizzes,
            'total': Quiz.objects.count(),
            'easy_count': Quiz.objects.filter(difficulty='easy').count(),
            'medium_count': Quiz.objects.filter(difficulty='medium').count(),
            'hard_count': Quiz.objects.filter(difficulty='hard').count(),
            'total_attempts': QuizResult.objects.count(),
            'current_difficulty': current_difficulty,
        }
        return TemplateResponse(request, 'admin/quizzes_page.html', context)

    def index(self, request, extra_context=None):
        from django.shortcuts import redirect
        return redirect('sign_admin:dashboard')


# Create custom admin site
sign_admin = SignLanguageAdminSite(name='sign_admin')

# Register default models
from django.contrib.auth.models import User, Group
sign_admin.register(User)
sign_admin.register(Group)
