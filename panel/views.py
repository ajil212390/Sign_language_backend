from django.shortcuts import render, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.db.models import Avg
from lessons.models import Lesson
from quizzes.models import Quiz, Question, QuizResult


@staff_member_required
def dashboard(request):
    total_users = User.objects.count()
    total_lessons = Lesson.objects.count()
    published_lessons = Lesson.objects.filter(status='published').count()
    total_quizzes = Quiz.objects.count()
    total_attempts = QuizResult.objects.count()
    avg_score = QuizResult.objects.aggregate(avg=Avg('percentage'))['avg'] or 0

    recent_users = User.objects.order_by('-date_joined')[:5]
    recent_results = QuizResult.objects.select_related('user', 'quiz').order_by('-completed_at')[:10]

    categories = {}
    for choice in Lesson.CATEGORY_CHOICES:
        categories[choice[1]] = Lesson.objects.filter(category=choice[0]).count()

    difficulties = {}
    for choice in Quiz.DIFFICULTY_CHOICES:
        difficulties[choice[1]] = Quiz.objects.filter(difficulty=choice[0]).count()

    return render(request, 'panel/dashboard.html', {
        'page': 'dashboard',
        'total_users': total_users,
        'total_lessons': total_lessons,
        'published_lessons': published_lessons,
        'total_quizzes': total_quizzes,
        'total_attempts': total_attempts,
        'avg_score': round(avg_score, 1),
        'recent_users': recent_users,
        'recent_results': recent_results,
        'categories': categories,
        'difficulties': difficulties,
    })


@staff_member_required
def lessons_list(request):
    lessons = Lesson.objects.all().order_by('-created_at')

    current_filter = ''
    category = request.GET.get('category', '')
    status = request.GET.get('status', '')

    if category:
        lessons = lessons.filter(category=category)
        current_filter = category
    if status:
        lessons = lessons.filter(status=status)
        current_filter = status

    return render(request, 'panel/lessons.html', {
        'page': 'lessons',
        'lessons': lessons,
        'total': Lesson.objects.count(),
        'published': Lesson.objects.filter(status='published').count(),
        'drafts': Lesson.objects.filter(status='draft').count(),
        'current_filter': current_filter,
    })


@staff_member_required
def lesson_detail(request, pk):
    lesson = get_object_or_404(Lesson, pk=pk)
    quizzes = Quiz.objects.filter(lesson=lesson).prefetch_related('questions')

    return render(request, 'panel/lesson_detail.html', {
        'page': 'lessons',
        'lesson': lesson,
        'quizzes': quizzes,
    })


@staff_member_required
def lesson_add(request):
    from django.shortcuts import redirect
    return redirect('/admin/lessons/lesson/add/')


@staff_member_required
def quizzes_list(request):
    quizzes = Quiz.objects.select_related('lesson').prefetch_related('questions', 'results').order_by('-created_at')

    current_filter = ''
    difficulty = request.GET.get('difficulty', '')
    if difficulty:
        quizzes = quizzes.filter(difficulty=difficulty)
        current_filter = difficulty

    return render(request, 'panel/quizzes.html', {
        'page': 'quizzes',
        'quizzes': quizzes,
        'total': Quiz.objects.count(),
        'easy': Quiz.objects.filter(difficulty='easy').count(),
        'medium': Quiz.objects.filter(difficulty='medium').count(),
        'hard': Quiz.objects.filter(difficulty='hard').count(),
        'total_attempts': QuizResult.objects.count(),
        'current_filter': current_filter,
    })


@staff_member_required
def quiz_detail(request, pk):
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = Question.objects.filter(quiz=quiz).prefetch_related('choices').order_by('order')
    results = QuizResult.objects.filter(quiz=quiz).select_related('user').order_by('-completed_at')[:20]

    return render(request, 'panel/quiz_detail.html', {
        'page': 'quizzes',
        'quiz': quiz,
        'questions': questions,
        'results': results,
    })


@staff_member_required
def quiz_add(request):
    from django.shortcuts import redirect
    return redirect('/admin/quizzes/quiz/add/')


@staff_member_required
def results_list(request):
    results = QuizResult.objects.select_related('user', 'quiz', 'quiz__lesson').order_by('-completed_at')
    total = results.count()
    avg_score = QuizResult.objects.aggregate(avg=Avg('percentage'))['avg'] or 0
    passed = QuizResult.objects.filter(percentage__gte=70).count()
    failed = QuizResult.objects.filter(percentage__lt=40).count()

    return render(request, 'panel/results.html', {
        'page': 'results',
        'results': results,
        'total': total,
        'avg_score': round(avg_score, 1),
        'passed': passed,
        'failed': failed,
    })


@staff_member_required
def users_list(request):
    users = User.objects.prefetch_related('quiz_results').order_by('-date_joined')

    return render(request, 'panel/users.html', {
        'page': 'users',
        'users': users,
        'total': users.count(),
        'staff': User.objects.filter(is_staff=True).count(),
        'active': User.objects.filter(is_active=True).count(),
    })
