from django.http import Http404
from django.shortcuts import get_object_or_404, render
from core.models import SiteSettings
from .models import LeadershipMember, Partner, Project, Sector, Service


def sector_list_view(request):
    settings_obj = SiteSettings.get_solo()
    sectors = Sector.objects.filter(is_published=True).prefetch_related("services")

    context = {
        "site_settings": settings_obj,
        "sectors": sectors,
        "page_title": f"Business Sectors | {settings_obj.company_name}",
        "meta_description": f"Explore the registered business sectors of {settings_obj.company_name}.",
    }
    return render(request, "portfolio/sector_list.html", context)


def sector_detail_view(request, slug):
    settings_obj = SiteSettings.get_solo()
    sector = get_object_or_404(Sector, slug=slug, is_published=True)
    services = sector.services.filter(is_published=True)
    projects = sector.projects.filter(is_verified=True, is_published=True)
    activities_list = [
        line.strip()
        for line in (sector.detailed_activities or "").splitlines()
        if line.strip()
    ]

    context = {
        "site_settings": settings_obj,
        "sector": sector,
        "activities_list": activities_list,
        "services": services,
        "projects": projects,
        "page_title": f"{sector.name} | {settings_obj.company_name}",
        "meta_description": sector.summary,
    }
    return render(request, "portfolio/sector_detail.html", context)


def service_list_view(request):
    settings_obj = SiteSettings.get_solo()
    services = Service.objects.filter(is_published=True).select_related("sector")

    context = {
        "site_settings": settings_obj,
        "services": services,
        "page_title": f"Our Services | {settings_obj.company_name}",
        "meta_description": f"Discover services offered by {settings_obj.company_name}.",
    }
    return render(request, "portfolio/service_list.html", context)


def service_detail_view(request, slug):
    settings_obj = SiteSettings.get_solo()
    service = get_object_or_404(Service, slug=slug, is_published=True)
    if not service.has_detail_page:
        raise Http404("This service does not have a separate detail page.")

    context = {
        "site_settings": settings_obj,
        "service": service,
        "page_title": f"{service.title} | {settings_obj.company_name}",
        "meta_description": service.summary,
    }
    return render(request, "portfolio/service_detail.html", context)


def project_list_view(request):
    settings_obj = SiteSettings.get_solo()
    selected_sector_slug = request.GET.get("sector", "").strip()
    selected_status = request.GET.get("status", "").strip()

    projects = Project.objects.filter(
        is_verified=True,
        is_published=True,
    ).select_related("sector")

    if selected_sector_slug:
        projects = projects.filter(sector__slug=selected_sector_slug)

    if selected_status in dict(Project.Status.choices):
        projects = projects.filter(status=selected_status)

    sectors = Sector.objects.filter(is_published=True)

    context = {
        "site_settings": settings_obj,
        "projects": projects,
        "sectors": sectors,
        "statuses": Project.Status.choices,
        "selected_sector": selected_sector_slug,
        "selected_status": selected_status,
        "page_title": f"Projects | {settings_obj.company_name}",
        "meta_description": f"Verified projects delivered by {settings_obj.company_name}.",
    }
    return render(request, "portfolio/project_list.html", context)


def project_detail_view(request, slug):
    settings_obj = SiteSettings.get_solo()
    project = get_object_or_404(
        Project.objects.select_related("sector"),
        slug=slug,
        is_verified=True,
        is_published=True,
    )

    context = {
        "site_settings": settings_obj,
        "project": project,
        "page_title": f"{project.title} | {settings_obj.company_name}",
        "meta_description": project.summary,
    }
    return render(request, "portfolio/project_detail.html", context)


def leadership_list_view(request):
    settings_obj = SiteSettings.get_solo()
    leaders = LeadershipMember.objects.filter(is_published=True)
    if not settings_obj.show_leadership_page and not leaders.exists():
        raise Http404("Leadership page is not currently published.")

    context = {
        "site_settings": settings_obj,
        "leaders": leaders,
        "page_title": f"Leadership | {settings_obj.company_name}",
        "meta_description": f"Leadership team at {settings_obj.company_name}.",
    }
    return render(request, "portfolio/leadership_list.html", context)

def leadership_detail_view(request, slug):
    settings_obj = SiteSettings.get_solo()
    leader = get_object_or_404(LeadershipMember, slug=slug, is_published=True)
    focus_list = [
        line.strip().lstrip("-•").strip()
        for line in (leader.focus_areas or "").splitlines()
        if line.strip()
    ]
    bio_paragraphs = [
        p.strip()
        for p in (leader.bio or "").split("\n\n")
        if p.strip()
    ]

    context = {
        "site_settings": settings_obj,
        "leader": leader,
        "focus_list": focus_list,
        "bio_paragraphs": bio_paragraphs,
        "page_title": f"{leader.full_name} | {settings_obj.company_name}",
        "meta_description": leader.short_summary or f"{leader.full_name} — {leader.role_title}",
    }
    return render(request, "portfolio/leadership_detail.html", context)


def partner_list_view(request):
    settings_obj = SiteSettings.get_solo()
    partners = Partner.objects.filter(is_published=True)
    if not settings_obj.show_partners_page and not partners.exists():
        raise Http404("Partners page is not currently published.")

    context = {
        "site_settings": settings_obj,
        "partners": partners,
        "page_title": f"Partners | {settings_obj.company_name}",
        "meta_description": f"Partners collaborating with {settings_obj.company_name}.",
    }
    return render(request, "portfolio/partner_list.html", context)