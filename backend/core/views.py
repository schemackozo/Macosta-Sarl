from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.authentication import SessionAuthentication, TokenAuthentication
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import sys
from .models import Category, Project, ProjectImage, BlogPost, BlogPostImage, UserProfile
from .serializers import (
    CategorySerializer, ProjectSerializer,
    ProjectImageSerializer, BlogPostSerializer, BlogPostImageSerializer,
    UserSerializer, UserRoleSerializer
)
from .permissions import IsAdminProfileOrReadOnly


class StandardPagination(PageNumberPagination):
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 100


@csrf_exempt
def login_view(request):
    """
    Custom login view that returns token and user data
    """
    if request.method != 'POST':
        return JsonResponse({'detail': 'POST method required'}, status=405)
    
    import json
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'detail': 'Invalid JSON'}, status=400)
    
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return JsonResponse({'detail': 'Username and password required'}, status=400)
    
    user = authenticate(request, username=username, password=password)
    
    if user is None:
        return JsonResponse({'detail': 'Invalid credentials'}, status=401)
    
    # Get or create token
    token, created = Token.objects.get_or_create(user=user)
    
    # Serialize user data
    user_serializer = UserSerializer(user)
    
    return JsonResponse({
        'token': token.key,
        'user': user_serializer.data
    })


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    lookup_field = 'slug'
    permission_classes = [IsAdminProfileOrReadOnly]
    pagination_class = StandardPagination

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().order_by('-created_at')
    serializer_class = ProjectSerializer
    lookup_field = 'slug'
    permission_classes = [IsAdminProfileOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'status', 'technical_partner']
    search_fields = ['title', 'description', 'technical_partner', 'location']
    ordering_fields = ['start_date', 'end_date', 'created_at']
    pagination_class = StandardPagination

class ProjectImageViewSet(viewsets.ModelViewSet):
    queryset = ProjectImage.objects.all()
    serializer_class = ProjectImageSerializer
    permission_classes = [IsAdminProfileOrReadOnly]

    def create(self, request, *args, **kwargs):
        # Get project_id from URL or request data
        project_id = kwargs.get('project_pk') or request.data.get('project')
        if not project_id:
            return Response({'detail': 'project is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            project = Project.objects.get(pk=project_id)
        except Project.DoesNotExist:
            return Response({'detail': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)
        
        # Add project to request data
        data = request.data.copy()
        data['project'] = project_id
        
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save(project=project)
        
        return Response(self.get_serializer(instance).data, status=status.HTTP_201_CREATED)

class BlogPostImageViewSet(viewsets.ModelViewSet):
    queryset = BlogPostImage.objects.all()
    serializer_class = BlogPostImageSerializer
    permission_classes = [IsAdminProfileOrReadOnly]

    def create(self, request, *args, **kwargs):
        # Get post_id from URL or request data
        post_id = kwargs.get('post_pk') or request.data.get('post')
        if not post_id:
            return Response({'detail': 'post is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            post = BlogPost.objects.get(pk=post_id)
        except BlogPost.DoesNotExist:
            return Response({'detail': 'BlogPost not found'}, status=status.HTTP_404_NOT_FOUND)
        
        # Add post to request data
        data = request.data.copy()
        data['post'] = post_id
        
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        instance = serializer.save(post=post)
        
        return Response(self.get_serializer(instance).data, status=status.HTTP_201_CREATED)

class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all().order_by('-published_at')
    serializer_class = BlogPostSerializer
    lookup_field = 'slug'
    permission_classes = [IsAdminProfileOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['categories', 'author', 'is_published']
    search_fields = ['title', 'content']
    ordering_fields = ['published_at', 'created_at']
    pagination_class = StandardPagination

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            instance = self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            # Get the response serializer with the instance
            response_serializer = self.get_serializer(instance)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED, headers=headers)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def perform_create(self, serializer):
        instance = serializer.save(author=self.request.user)
        # Reload to ensure all relationships are properly loaded
        return BlogPost.objects.get(pk=instance.pk)

    def get_queryset(self):
        # Anonymous or non-admin users should only see published posts
        qs = BlogPost.objects.all()
        user = getattr(self.request, 'user', None)
        profile = getattr(user, 'profile', None)
        is_admin = bool(profile and getattr(profile, 'role', None) == 'admin')
        if user is None or not user.is_authenticated or not is_admin:
            return qs.filter(is_published=True)
        return qs


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminProfileOrReadOnly]
    authentication_classes = [SessionAuthentication, TokenAuthentication]
    lookup_field = 'pk'
    
    def get_serializer_class(self):
        if self.action == 'list' or self.action == 'retrieve':
            return UserSerializer
        return UserSerializer
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current authenticated user"""
        if request.user.is_authenticated:
            serializer = self.get_serializer(request.user)
            return Response(serializer.data)
        return Response({'detail': 'Not authenticated'}, status=status.HTTP_401_UNAUTHORIZED)
    
    def get_permissions(self):
        """Allow any authenticated user to access /users/me/"""
        if self.action == 'me':
            return [permissions.IsAuthenticated()]
        return super().get_permissions()
    
    @action(detail=True, methods=['put', 'patch'])
    def update_role(self, request, pk=None):
        user = self.get_object()
        serializer = UserRoleSerializer(data=request.data)
        if serializer.is_valid():
            role = serializer.validated_data['role']
            profile, created = UserProfile.objects.get_or_create(user=user)
            profile.role = role
            profile.save()
            return Response({'status': 'role updated'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def create(self, request, *args, **kwargs):
        import logging
        logger = logging.getLogger(__name__)
        logger.info(f"Creating user with data: {request.data}")
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            logger.error(f"Serializer validation errors: {serializer.errors}")
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        try:
            user = User.objects.create_user(
                username=serializer.validated_data['username'],
                email=serializer.validated_data.get('email', ''),
                password=serializer.validated_data.get('password', None) or User.objects.make_random_password(),
                first_name=serializer.validated_data.get('first_name', ''),
                last_name=serializer.validated_data.get('last_name', '')
            )
            # Get or create user profile (signal may have already created it)
            profile, created = UserProfile.objects.get_or_create(
                user=user,
                defaults={
                    'role': serializer.validated_data.get('role', 'viewer'),
                    'bio': serializer.validated_data.get('bio', '')
                }
            )
            # Update profile if it was already created by signal
            if not created:
                profile.role = serializer.validated_data.get('role', 'viewer')
                profile.bio = serializer.validated_data.get('bio', '')
            # Handle profile picture upload
            if 'profile_picture' in request.FILES:
                profile.profile_picture = request.FILES['profile_picture']
            profile.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            logger.error(f"Error creating user: {str(e)}")
            return Response({'detail': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            # Update user fields
            if 'email' in serializer.validated_data:
                instance.email = serializer.validated_data['email']
            if 'first_name' in serializer.validated_data:
                instance.first_name = serializer.validated_data['first_name']
            if 'last_name' in serializer.validated_data:
                instance.last_name = serializer.validated_data['last_name']
            instance.save()
            # Update profile
            profile, created = UserProfile.objects.get_or_create(user=instance)
            if 'role' in serializer.validated_data:
                profile.role = serializer.validated_data['role']
            if 'bio' in serializer.validated_data:
                profile.bio = serializer.validated_data['bio']
            # Handle profile picture upload
            if 'profile_picture' in request.FILES:
                profile.profile_picture = request.FILES['profile_picture']
            profile.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
