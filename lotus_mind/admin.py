from django.contrib import admin
from .models import Student, MoodEntry, Resource

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_id', 'course', 'year_level')
    search_fields = ('user__first_name', 'user__last_name', 'student_id')

@admin.register(MoodEntry)
class MoodEntryAdmin(admin.ModelAdmin):
    list_display = ('student', 'mood_level', 'created_at')
    list_filter = ('mood_level', 'created_at')
    date_hierarchy = 'created_at'

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'resource_type', 'created_at')
    list_filter = ('resource_type',)