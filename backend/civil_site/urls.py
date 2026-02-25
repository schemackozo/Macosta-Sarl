from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.authtoken.views import obtain_auth_token
from core.views import login_view

urlpatterns = [
    path('api/', include('core.urls')),
    path('api-auth/', include('rest_framework.urls')),
    path('api/auth/login/', login_view, name='api_login'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
