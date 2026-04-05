from rest_framework import permissions

class IsAdminOrAnalystReadOnly(permissions.BasePermission):
    """
    The core RBAC rule for Financial Records:
    - Admins get full CRUD access.
    - Analysts get Read-Only (GET, HEAD, OPTIONS).
    - Viewers get completely blocked (False).
    """
    def has_permission(self, request, view):
        #reject if not logged in
        if not request.user or not request.user.is_authenticated:
            return False

        #admins can do anything
        if request.user.role == 'ADMIN':
            return True

        #analysts can only use "safe" methods (like GETting data)
        if request.user.role == 'ANALYST' and request.method in permissions.SAFE_METHODS:
            return True

        # Viewer or Analyst trying to POST/DELETE get blocked
        return False