from django.contrib import admin
from .models import Project, ProjectImage


class ProjectImageInline(admin.TabularInline):
    """Inline admin for project images"""
    model = ProjectImage
    extra = 1
    fields = ['image', 'alt_text']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin interface for Project model"""
    list_display = ['title', 'category', 'is_published', 'created_at']
    list_filter = ['category', 'is_published', 'created_at']
    search_fields = ['title', 'description', 'skills']
    ordering = ['-created_at']
    inlines = [ProjectImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'category')
        }),
        ('Project Details', {
            'fields': ('skills',)
        }),
        ('External Links', {
            'fields': ('github_url', 'demo_url', 'apk_url', 'drive_url', 'linkedin_url'),
            'classes': ('collapse',),
        }),
        ('Status', {
            'fields': ('is_published',)
        }),
    )
    
    readonly_fields = ['created_at']


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    """Admin interface for ProjectImage model"""
    list_display = ['project', 'image', 'created_at']
    list_filter = ['project', 'created_at']
    readonly_fields = ['created_at']
