from django.contrib import admin
from django.utils.html import format_html
from .models import Quiz, Question, Choice, QuizResult


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4
    max_num = 4
    min_num = 4

    class Media:
        css = { 'all': ('admin/css/quiz_admin.css',) }
        js = ('admin/js/quiz_admin.js',)


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1
    min_num = 1


class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'lesson', 'difficulty_badge', 'question_count', 'created_at')
    list_filter = ('difficulty', 'lesson__category', 'created_at')
    search_fields = ('title', 'lesson__title')
    inlines = [QuestionInline]

    def difficulty_badge(self, obj):
        colors = {
            'easy': ('#dcfce7', '#16a34a'),
            'medium': ('#fef3c7', '#d97706'),
            'hard': ('#fee2e2', '#dc2626'),
        }
        bg, fg = colors.get(obj.difficulty, ('#f5f5f5', '#737373'))
        return format_html(
            '<span style="background:{};color:{};padding:3px 10px;border-radius:3px;font-size:11px;font-weight:600;">{}</span>',
            bg, fg, obj.get_difficulty_display()
        )
    difficulty_badge.short_description = 'Difficulty'

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = 'Questions'


class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'quiz', 'choice_display', 'order')
    list_filter = ('quiz',)
    search_fields = ('text',)
    inlines = [ChoiceInline]

    class Media:
        css = { 'all': ('admin/css/quiz_admin.css',) }
        js = ('admin/js/quiz_admin.js',)

    def choice_display(self, obj):
        choices = obj.choices.all()
        html = ''
        for choice in choices:
            if choice.is_correct:
                html += format_html(
                    '<span style="background:#dcfce7;color:#16a34a;padding:2px 8px;border-radius:3px;margin-right:4px;font-weight:600;">{}</span> ',
                    choice.text
                )
            else:
                html += format_html(
                    '<span style="background:#f5f5f5;color:#525252;padding:2px 8px;border-radius:3px;margin-right:4px;">{}</span> ',
                    choice.text
                )
        return format_html(html) if html else '—'
    choice_display.short_description = 'Options'


class QuizResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score_display', 'total', 'percentage_display', 'completed_at')
    list_filter = ('quiz', 'completed_at')
    search_fields = ('user__username', 'quiz__title')
    readonly_fields = ('user', 'quiz', 'score', 'total', 'percentage', 'completed_at')

    def score_display(self, obj):
        return format_html('<strong>{}/{}</strong>', obj.score, obj.total)
    score_display.short_description = 'Score'

    def percentage_display(self, obj):
        if obj.percentage >= 70:
            style = 'background:#dcfce7;color:#16a34a;'
        elif obj.percentage >= 40:
            style = 'background:#fef3c7;color:#d97706;'
        else:
            style = 'background:#fee2e2;color:#dc2626;'
        return format_html(
            '<span style="{}padding:2px 8px;border-radius:3px;font-size:12px;font-weight:600;">{}%</span>',
            style, obj.percentage
        )
    percentage_display.short_description = 'Percentage'
