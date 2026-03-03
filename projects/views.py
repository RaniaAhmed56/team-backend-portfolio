from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Project, ProjectImage
from .serializers import ProjectSerializer, ProjectListSerializer, ProjectImageSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Project model
    Provides list, create, retrieve, update, delete actions
    Filters projects by category and published status
    """
    queryset = Project.objects.filter(is_published=True)
    serializer_class = ProjectSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['title', 'description', 'skills']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']

    def get_serializer_class(self):
        """Use lightweight serializer for list view"""
        if self.action == 'list':
            return ProjectListSerializer
        return ProjectSerializer

    def get_queryset(self):
        """Filter by category if provided"""
        queryset = super().get_queryset()
        category = self.request.query_params.get('category', None)
        
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset

    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get all available project categories"""
        categories = [{'value': choice[0], 'label': choice[1]} 
                     for choice in Project.CATEGORY_CHOICES]
        return Response(categories)

    @action(detail=True, methods=['post'])
    def upload_image(self, request, pk=None):
        """Upload image for specific project"""
        project = self.get_object()
        serializer = ProjectImageSerializer(data=request.data)
        
        if serializer.is_valid():
            serializer.save(project=project)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['get'])
    def images(self, request, pk=None):
        """Get all images for specific project"""
        project = self.get_object()
        images = project.images.all()
        serializer = ProjectImageSerializer(images, many=True)
        return Response(serializer.data)


class ProjectImageViewSet(viewsets.ModelViewSet):
    """
    ViewSet for ProjectImage model
    Allows managing project images
    """
    queryset = ProjectImage.objects.all()
    serializer_class = ProjectImageSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['project']
