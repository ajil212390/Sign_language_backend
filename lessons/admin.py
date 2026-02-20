from django.contrib import admin
from django.utils.html import format_html
from .models import Lesson


class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status_badge', 'image_preview', 'created_at')
    list_filter = ('category', 'status')
    search_fields = ('title', 'description')
    actions = ['publish_lessons', 'draft_lessons']

    def status_badge(self, obj):
        if obj.status == 'published':
            return format_html(
                '<span style="background:#dcfce7;color:#16a34a;padding:3px 10px;border-radius:3px;font-size:11px;font-weight:600;">Published</span>'
            )
        return format_html(
            '<span style="background:#fef3c7;color:#d97706;padding:3px 10px;border-radius:3px;font-size:11px;font-weight:600;">Draft</span>'
        )
    status_badge.short_description = 'Status'

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="40" height="40" style="object-fit:cover; border-radius:4px;" />', obj.image.url)
        return "—"
    image_preview.short_description = 'Image'

    @admin.action(description='Publish selected lessons')
    def publish_lessons(self, request, queryset):
        count = queryset.update(status='published')
        self.message_user(request, f'{count} lesson(s) published.')

    @admin.action(description='Move to draft')
    def draft_lessons(self, request, queryset):
        count = queryset.update(status='draft')
        self.message_user(request, f'{count} lesson(s) moved to draft.')
