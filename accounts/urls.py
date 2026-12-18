from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.staff_login_view, name="login"),
    path("logout/", views.staff_logout_view, name="logout"),
    path("staff/", views.staff_list_view, name="staff_list"),
    path("staff/new-site-manager/", views.create_site_manager_view, name="create_site_manager"),
    path("staff/<int:user_id>/toggle-active/", views.toggle_site_manager_status_view, name="toggle_site_manager_active"),
    path("staff/<int:user_id>/reset-password/", views.reset_site_manager_password_view, name="reset_site_manager_password"),
]