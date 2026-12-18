from django.contrib import messages
from django.contrib.auth import login, logout
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .decorators import main_admin_required, staff_dashboard_required
from .forms import SiteManagerCreateForm, SiteManagerPasswordResetForm, StaffLoginForm
from .models import User


def staff_login_view(request):
    if request.user.is_authenticated and (request.user.is_main_admin or request.user.is_site_manager):
        return redirect("dashboard:overview")

    if request.method == "POST":
        form = StaffLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if not (user.is_main_admin or user.is_site_manager):
                messages.error(request, "This account does not have dashboard access.")
                return redirect("accounts:login")
            login(request, user)
            messages.success(request, f"Welcome back, {user.get_full_name() or user.username}.")
            next_url = request.GET.get("next") or "dashboard:overview"
            return redirect(next_url)
        messages.error(request, "Invalid username or password.")
    else:
        form = StaffLoginForm(request)

    return render(request, "accounts/login.html", {"form": form, "page_title": "Staff Login"})


@staff_dashboard_required
@require_POST
def staff_logout_view(request):
    logout(request)
    messages.info(request, "You have been signed out.")
    return redirect("accounts:login")


@main_admin_required
def staff_list_view(request):
    site_managers = User.objects.filter(role=User.Role.SITE_MANAGER).select_related("created_by").order_by("-date_joined")
    main_admins = User.objects.filter(role=User.Role.MAIN_ADMIN).order_by("username")

    return render(
        request,
        "accounts/staff_list.html",
        {
            "site_managers": site_managers,
            "main_admins": main_admins,
            "page_title": "Manage Staff Accounts",
        },
    )


@main_admin_required
def create_site_manager_view(request):
    if request.method == "POST":
        form = SiteManagerCreateForm(request.POST)
        if form.is_valid():
            manager = form.save(commit=True, creator=request.user)
            messages.success(request, f"Site Manager account created for '{manager.username}'.")
            return redirect("accounts:staff_list")
        messages.error(request, "Please fix the errors below.")
    else:
        form = SiteManagerCreateForm(initial={"is_active": True})

    return render(
        request,
        "accounts/create_site_manager.html",
        {
            "form": form,
            "page_title": "Create Site Manager",
        },
    )


@main_admin_required
@require_POST
def toggle_site_manager_status_view(request, user_id):
    manager = get_object_or_404(User, pk=user_id, role=User.Role.SITE_MANAGER)
    manager.is_active = not manager.is_active
    manager.save(update_fields=["is_active"])
    state_label = "activated" if manager.is_active else "deactivated"
    messages.success(request, f"Site Manager '{manager.username}' has been {state_label}.")
    return redirect("accounts:staff_list")


@main_admin_required
def reset_site_manager_password_view(request, user_id):
    manager = get_object_or_404(User, pk=user_id, role=User.Role.SITE_MANAGER)
    if request.method == "POST":
        form = SiteManagerPasswordResetForm(user=manager, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f"Password updated for Site Manager '{manager.username}'.")
            return redirect("accounts:staff_list")
    else:
        form = SiteManagerPasswordResetForm(user=manager)

    return render(
        request,
        "accounts/reset_password.html",
        {
            "form": form,
            "manager": manager,
            "page_title": f"Reset Password — {manager.username}",
        },
    )