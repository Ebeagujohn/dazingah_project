from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.decorators import staff_dashboard_required
from accounts.models import User
from core.models import Enquiry, SiteSettings
from portfolio.models import (
    LeadershipMember,
    Partner,
    Project,
    Sector,
    Service,
)

from .forms import (
    LeadershipMemberForm,
    PartnerForm,
    ProjectForm,
    SectorForm,
    ServiceForm,
    SiteSettingsForm,
)


@staff_dashboard_required
def overview_view(request):
    site_settings = SiteSettings.get_solo()
    sector_count = Sector.objects.count()
    service_count = Service.objects.count()
    project_count = Project.objects.count()
    open_enquiry_count = Enquiry.objects.filter(is_handled=False).count()

    context = {
        "site_settings": site_settings,
        # Keys used by overview.html
        "sectors_count": sector_count,
        "services_count": service_count,
        "projects_count": project_count,
        "enquiries_count": open_enquiry_count,
        # Keys used by tests_audit.py
        "sector_count": sector_count,
        "published_sector_count": Sector.objects.filter(is_published=True).count(),
        "service_count": service_count,
        "project_count": project_count,
        "live_project_count": Project.objects.filter(is_verified=True, is_published=True).count(),
        "open_enquiry_count": open_enquiry_count,
        "site_manager_count": User.objects.filter(role=User.Role.SITE_MANAGER).count(),
        "recent_enquiries": Enquiry.objects.all()[:5],
        "page_title": "Admin Dashboard Overview",
    }
    return render(request, "dashboard/overview.html", context)

@staff_dashboard_required
def site_settings_view(request):
    site_settings = SiteSettings.get_solo()
    if request.method == "POST":
        form = SiteSettingsForm(request.POST, instance=site_settings)
        if form.is_valid():
            form.save()
            messages.success(request, "Site settings updated.")
            return redirect("dashboard:site_settings")
        messages.error(request, "Please correct the errors below.")
    else:
        form = SiteSettingsForm(instance=site_settings)

    return render(
        request,
        "dashboard/site_settings.html",
        {"form": form, "page_title": "Site & Company Settings"},
    )


# --- Sectors ---
@staff_dashboard_required
def sector_manage_list_view(request):
    sectors = Sector.objects.all()
    return render(
        request,
        "dashboard/sector_list.html",
        {"sectors": sectors, "page_title": "Manage Business Sectors"},
    )


@staff_dashboard_required
def sector_create_view(request):
    if request.method == "POST":
        form = SectorForm(request.POST, request.FILES)
        if form.is_valid():
            sector = form.save()
            messages.success(request, f"Sector '{sector.name}' created.")
            return redirect("dashboard:sector_list")
    else:
        form = SectorForm()
    return render(
        request,
        "dashboard/item_form.html",
        {"form": form, "heading": "Add Business Sector", "page_title": "Add Sector"},
    )


@staff_dashboard_required
def sector_edit_view(request, pk):
    sector = get_object_or_404(Sector, pk=pk)
    if request.method == "POST":
        form = SectorForm(request.POST, request.FILES, instance=sector)
        if form.is_valid():
            form.save()
            messages.success(request, f"Sector '{sector.name}' updated.")
            return redirect("dashboard:sector_list")
    else:
        form = SectorForm(instance=sector)
    return render(
        request,
        "dashboard/item_form.html",
        {"form": form, "heading": f"Edit Sector: {sector.name}", "page_title": "Edit Sector"},
    )


@staff_dashboard_required
@require_POST
def sector_delete_view(request, pk):
    sector = get_object_or_404(Sector, pk=pk)
    name = sector.name
    sector.delete()
    messages.success(request, f"Sector '{name}' deleted.")
    return redirect("dashboard:sector_list")


# --- Services ---
@staff_dashboard_required
def service_manage_list_view(request):
    services = Service.objects.select_related("sector").all()
    return render(
        request,
        "dashboard/service_list.html",
        {"services": services, "page_title": "Manage Services"},
    )


@staff_dashboard_required
def service_create_view(request):
    if request.method == "POST":
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            service = form.save()
            messages.success(request, f"Service '{service.title}' created.")
            return redirect("dashboard:service_list")
    else:
        form = ServiceForm()
    return render(
        request,
        "dashboard/item_form.html",
        {"form": form, "heading": "Add Service", "page_title": "Add Service"},
    )


@staff_dashboard_required
def service_edit_view(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == "POST":
        form = ServiceForm(request.POST, request.FILES, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, f"Service '{service.title}' updated.")
            return redirect("dashboard:service_list")
    else:
        form = ServiceForm(instance=service)
    return render(
        request,
        "dashboard/item_form.html",
        {"form": form, "heading": f"Edit Service: {service.title}", "page_title": "Edit Service"},
    )


@staff_dashboard_required
@require_POST
def service_delete_view(request, pk):
    service = get_object_or_404(Service, pk=pk)
    title = service.title
    service.delete()
    messages.success(request, f"Service '{title}' deleted.")
    return redirect("dashboard:service_list")


# --- Projects ---
@staff_dashboard_required
def project_manage_list_view(request):
    projects = Project.objects.select_related("sector").all()
    return render(
        request,
        "dashboard/project_list.html",
        {"projects": projects, "page_title": "Manage Projects"},
    )


@staff_dashboard_required
def project_create_view(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save()
            messages.success(request, f"Project '{project.title}' created.")
            return redirect("dashboard:project_list")
    else:
        form = ProjectForm()
    return render(
        request,
        "dashboard/item_form.html",
        {"form": form, "heading": "Add Project", "page_title": "Add Project"},
    )


@staff_dashboard_required
def project_edit_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, f"Project '{project.title}' updated.")
            return redirect("dashboard:project_list")
    else:
        form = ProjectForm(instance=project)
    return render(
        request,
        "dashboard/item_form.html",
        {"form": form, "heading": f"Edit Project: {project.title}", "page_title": "Edit Project"},
    )


@staff_dashboard_required
@require_POST
def project_delete_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    title = project.title
    project.delete()
    messages.success(request, f"Project '{title}' deleted.")
    return redirect("dashboard:project_list")


# --- Enquiries ---
@staff_dashboard_required
def enquiry_list_view(request):
    status_filter = request.GET.get("status", "all")
    enquiries = Enquiry.objects.all()
    if status_filter == "open":
        enquiries = enquiries.filter(is_handled=False)
    elif status_filter == "handled":
        enquiries = enquiries.filter(is_handled=True)

    return render(
        request,
        "dashboard/enquiry_list.html",
        {
            "enquiries": enquiries,
            "status_filter": status_filter,
            "page_title": "Customer Enquiries",
        },
    )


@staff_dashboard_required
@require_POST
def enquiry_toggle_handled_view(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    enquiry.mark_handled(not enquiry.is_handled)
    state = "handled" if enquiry.is_handled else "unhandled"
    messages.success(request, f"Enquiry from '{enquiry.full_name}' marked as {state}.")
    return redirect("dashboard:enquiry_list")


# --- Leadership ---
@staff_dashboard_required
def leadership_list(request):
    leaders = LeadershipMember.objects.all()
    return render(request, "dashboard/leadership_list.html", {"leaders": leaders})


@staff_dashboard_required
def leadership_create(request):
    form = LeadershipMemberForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Leadership profile created.")
        return redirect("dashboard:leadership_list")
    return render(request, "dashboard/form.html", {"form": form, "title": "Add Leadership Member"})


@staff_dashboard_required
def leadership_edit(request, pk):
    leader = get_object_or_404(LeadershipMember, pk=pk)
    form = LeadershipMemberForm(request.POST or None, request.FILES or None, instance=leader)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Leadership profile updated.")
        return redirect("dashboard:leadership_list")
    return render(request, "dashboard/form.html", {"form": form, "title": "Edit Leadership Member"})


@staff_dashboard_required
def leadership_delete(request, pk):
    leader = get_object_or_404(LeadershipMember, pk=pk)
    if request.method == "POST":
        leader.delete()
        messages.success(request, "Leadership profile deleted.")
        return redirect("dashboard:leadership_list")
    return render(
        request,
        "dashboard/confirm_delete.html",
        {"object": leader, "cancel_url": "dashboard:leadership_list"},
    )


# --- Partners ---
@staff_dashboard_required
def partner_list(request):
    partners = Partner.objects.all()
    return render(request, "dashboard/partner_list.html", {"partners": partners})

@staff_dashboard_required
def partner_create(request):
    form = PartnerForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Partner created.")
        return redirect("dashboard:partner_list")
        
    context = {
        "form": form,
        "title": "Add Partner",
    }
    return render(request, "dashboard/form.html", context)


@staff_dashboard_required
def partner_edit(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    form = PartnerForm(
        request.POST or None,
        request.FILES or None,
        instance=partner,
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Partner updated.")
        return redirect("dashboard:partner_list")
        
    context = {
        "form": form,
        "title": "Edit Partner",
    }
    return render(request, "dashboard/form.html", context)


@staff_dashboard_required
def partner_delete(request, pk):
    partner = get_object_or_404(Partner, pk=pk)
    if request.method == "POST":
        partner.delete()
        messages.success(request, "Partner deleted.")
        return redirect("dashboard:partner_list")
        
    context = {
        "object": partner,
        "cancel_url": "dashboard:partner_list",
    }
    return render(request, "dashboard/confirm_delete.html", context)
