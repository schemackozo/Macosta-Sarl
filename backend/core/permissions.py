from rest_framework import permissions

class IsAdminProfileOrReadOnly(permissions.BasePermission):
    """Allow read-only access to everyone. Only allow users with profile.role == 'admin' or superusers to modify."""

    def has_permission(self, request, view):
        # Safe methods are allowed for any request
        if request.method in permissions.SAFE_METHODS:
            return True

        # For write methods, require authenticated user
        user = request.user
        if not user or not user.is_authenticated:
            return False

        # Allow Django superusers to edit content
        if user.is_superuser:
            return True

        # Check for profile with admin role
        profile = getattr(user, 'profile', None)
        if profile and getattr(profile, 'role', None) == 'admin':
            return True
        return False