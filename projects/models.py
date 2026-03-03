from django.db import models


class Project(models.Model):
    """
    Project model for team portfolio
    Stores project information with multiple optional links and metadata
    """
    
    CATEGORY_CHOICES = [
        ('mobile', 'Mobile'),
        ('web', 'Web'),
        
        ('backend', 'Back-End'),
        
    ]

    # Required fields
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    # Optional fields
    skills = models.TextField(blank=True, null=True, help_text='Comma-separated list of skills')
    
    # Optional URLs
    github_url = models.URLField(blank=True, null=True)
    demo_url = models.URLField(blank=True, null=True)
    apk_url = models.URLField(blank=True, null=True)
    drive_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    
    # Status and timestamps
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    """
    Image model for project gallery
    Allows multiple images per project
    """
    project = models.ForeignKey(
        Project,
        related_name='images',
        on_delete=models.CASCADE
    )

    image = models.ImageField(upload_to="projects/%Y/%m/")
    alt_text = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Project Image'
        verbose_name_plural = 'Project Images'

    def __str__(self):
        return f"{self.project.title} - Image"
