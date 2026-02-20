from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView

from sign_backend.admin import sign_admin

# Register app models with the custom admin site
from lessons.admin import LessonAdmin
from lessons.models import Lesson
sign_admin.register(Lesson, LessonAdmin)

from quizzes.admin import QuizAdmin, QuestionAdmin, QuizResultAdmin
from quizzes.models import Quiz, Question, QuizResult
sign_admin.register(Quiz, QuizAdmin)
sign_admin.register(Question, QuestionAdmin)
sign_admin.register(QuizResult, QuizResultAdmin)

from progress.models import UserProgress
sign_admin.register(UserProgress)

urlpatterns = [
    path('panel/', include('panel.urls')),
    path('admin/', sign_admin.urls),

    path('api/auth/login/', TokenObtainPairView.as_view()),
    path('api/auth/', include('accounts.urls')),

    path('api/lessons/', include('lessons.urls')),
    path('api/progress/', include('progress.urls')),
    path('api/quizzes/', include('quizzes.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
