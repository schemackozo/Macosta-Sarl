from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet)
router.register(r'projects', views.ProjectViewSet)
router.register(r'project-images', views.ProjectImageViewSet)
router.register(r'blog-posts', views.BlogPostViewSet)
router.register(r'blog-images', views.BlogPostImageViewSet)
router.register(r'users', views.UserViewSet, basename='user')

urlpatterns = [
    # Router provides endpoints at /api/... from the project's main urls (which already includes 'api/')
    path('', include(router.urls)),
]
