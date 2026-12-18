from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def staff_dashboard_required(view_func):
    """Allows both Main Administrators and Site Managers into the custom dashboard."""
    @wraps(view_func)
    @login_required(login_url='accounts:login')
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_active and (request.user.is_main_admin or request.user.is_site_manager):
            return view_func(request, *args, **kwargs)
        raise PermissionDenied("You do not have permission to access the administrative dashboard.")
    return _wrapped_view


def main_admin_required(view_func):
    """Restricts sensitive actions (like creating/managing Site Managers) strictly to Main Admins."""
    @wraps(view_func)
    @login_required(login_url='accounts:login')
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_active and request.user.is_main_admin:
            return view_func(request, *args, **kwargs)
        raise PermissionDenied("Only a Main Administrator can perform this action.")
    return _wrapped_view