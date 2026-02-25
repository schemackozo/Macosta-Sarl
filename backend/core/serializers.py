from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Project, ProjectImage, BlogPost, BlogPostImage, UserProfile

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'name_fr', 'slug', 'description', 'description_fr']

class ProjectImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = ProjectImage
        fields = ['id', 'project', 'image', 'image_url', 'caption', 'order']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and hasattr(obj.image, 'url'):
            url = obj.image.url
            if request is not None:
                return request.build_absolute_uri(url)
            return url
        return None

class ProjectSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True
    )
    images = ProjectImageSerializer(many=True, read_only=True)
    featured_image_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'title_fr', 'slug', 'category', 'category_id',
            'description', 'description_fr', 'technical_partner', 'technical_partner_fr', 'location', 'status',
            'start_date', 'end_date', 'budget', 'funding', 'funding_fr', 'featured_image',
            'images', 'featured_image_url', 'created_at', 'updated_at'
        ]

    def get_featured_image_url(self, obj):
        request = self.context.get('request')
        if obj.featured_image and hasattr(obj.featured_image, 'url'):
            url = obj.featured_image.url
            if request is not None:
                return request.build_absolute_uri(url)
            return url
        return None

class BlogPostImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = BlogPostImage
        fields = ['id', 'post', 'image', 'image_url', 'caption', 'order']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and hasattr(obj.image, 'url'):
            url = obj.image.url
            if request is not None:
                return request.build_absolute_uri(url)
            return url
        return None

class BlogPostSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()
    categories = CategorySerializer(many=True, read_only=True)
    category_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Category.objects.all(),
        source='categories',
        write_only=True
    )
    featured_image_url = serializers.SerializerMethodField(read_only=True)
    image = serializers.ImageField(write_only=True, required=False)
    images = BlogPostImageSerializer(many=True, read_only=True)

    class Meta:
        model = BlogPost
        fields = [
            'id', 'title', 'title_fr', 'slug', 'author', 'content', 'content_fr',
            'featured_image', 'featured_image_url', 'categories', 'category_ids',
            'is_published', 'published_at', 'created_at', 'updated_at', 'image', 'images'
        ]
        extra_kwargs = {
            'featured_image': {'required': False, 'allow_null': True}
        }

    def get_featured_image_url(self, obj):
        request = self.context.get('request')
        if obj.featured_image and hasattr(obj.featured_image, 'url'):
            url = obj.featured_image.url
            if request is not None:
                return request.build_absolute_uri(url)
            return url
        return None
    
    def get_author(self, obj):
        if obj.author:
            return {
                'id': obj.author.id,
                'username': obj.author.username,
                'first_name': obj.author.first_name,
                'last_name': obj.author.last_name
            }
        return None

    def create(self, validated_data):
        image = validated_data.pop('image', None)
        if image:
            validated_data['featured_image'] = image
        return super().create(validated_data)

    def update(self, instance, validated_data):
        image = validated_data.pop('image', None)
        if image:
            validated_data['featured_image'] = image
        return super().update(instance, validated_data)

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=False)
    profile = serializers.SerializerMethodField()
    is_superuser = serializers.SerializerMethodField()
    profile_picture_url = serializers.SerializerMethodField()
    role = serializers.CharField(write_only=True, required=False)
    bio = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password', 'profile', 'is_superuser', 'profile_picture_url', 'role', 'bio']
    
    def get_profile(self, obj):
        # Handle both User objects and dicts
        if isinstance(obj, dict):
            return obj.get('profile', None)
        try:
            profile = obj.profile
            return {
                'id': profile.id,
                'role': profile.role,
                'bio': profile.bio,
                'profile_picture_url': self.get_profile_picture_url(obj)
            }
        except (UserProfile.DoesNotExist, AttributeError):
            return None
    
    def get_is_superuser(self, obj):
        # Handle both User objects and dicts
        if isinstance(obj, dict):
            return obj.get('is_superuser', False)
        return obj.is_superuser
    
    def get_profile_picture_url(self, obj):
        request = self.context.get('request')
        # Handle both User objects and dicts
        if isinstance(obj, dict):
            return obj.get('profile_picture_url', None)
        try:
            if obj.profile.profile_picture and hasattr(obj.profile.profile_picture, 'url'):
                url = obj.profile.profile_picture.url
                if request is not None:
                    return request.build_absolute_uri(url)
                return url
        except (AttributeError, ValueError):
            pass
        return None

class UserRoleSerializer(serializers.Serializer):
    role = serializers.ChoiceField(choices=['super_user', 'admin', 'author', 'viewer'])
