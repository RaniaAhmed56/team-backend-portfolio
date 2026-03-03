from rest_framework import serializers
from .models import Project, ProjectImage


class ProjectImageSerializer(serializers.ModelSerializer):
    """Serializer for project images"""
    
    class Meta:
        model = ProjectImage
        fields = ['id', 'image', 'alt_text', 'created_at']


class ProjectSerializer(serializers.ModelSerializer):
    """Serializer for projects with related images"""
    images = ProjectImageSerializer(many=True, read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    
    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_display',
            'skills',
            'github_url',
            'demo_url',
            'apk_url',
            'drive_url',
            'linkedin_url',
            'images',
            'is_published',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class ProjectListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for project list view"""
    images = ProjectImageSerializer(many=True, read_only=True)
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    
    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_display',
            'skills',
            'github_url',
            'demo_url',
            'images',
            'created_at',
        ]
