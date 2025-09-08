from django.contrib import admin
from .models import Student, Project

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'github', 'linkedin')
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'student', 'created_at')
    list_filter = ('student',)
    search_fields = ('title', 'description')
    prepopulated_fields = {"slug": ("title",)}
