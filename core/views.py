from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse

from portfolio.models import LeadershipMember, Project, Sector, Service

from .forms import EnquiryForm
from .models import SiteSettings


def domain_not_found(request, exception=None):
    return render(request, 'not_found.html', status=404)

def home(request):
    published_sectors = Sector.objects.filter(is_published=True).order_by("id")
    featured_services = Service.objects.filter(is_published=True, is_featured=True).order_by("id")[:3]
    featured_projects = Project.objects.filter(
        is_verified=True,
        is_published=True,
        is_featured=True,
    ).order_by("-id")[:2]

    context = {
        "sectors": published_sectors,
        "total_sectors_count": published_sectors.count(),
        "featured_services": featured_services,
        "featured_projects": featured_projects,
    }
    return render(request, "core/home.html", context)


def home_view(request):
    settings_obj = SiteSettings.get_solo()
    sectors = Sector.objects.filter(is_published=True).order_by("id")
    featured_services = Service.objects.filter(is_published=True, is_featured=True)[:6]
    featured_projects = Project.objects.filter(
        is_verified=True,
        is_published=True,
        is_featured=True,
    )[:6]

    core_values_list = [
        line.strip()
        for line in (settings_obj.core_values or "").splitlines()
        if line.strip()
    ]

    context = {
        "site_settings": settings_obj,
        "sectors": sectors,
        "featured_services": featured_services,
        "featured_projects": featured_projects,
        "core_values_list": core_values_list,
        "page_title": f"{settings_obj.company_name} | Corporate Overview",
        "meta_description": settings_obj.hero_subheadline,
    }
    return render(request, "core/home.html", context)


def about_view(request):
    settings_obj = SiteSettings.get_solo()
    core_values_list = [
        line.strip()
        for line in (settings_obj.core_values or "").splitlines()
        if line.strip()
    ]
    leaders = LeadershipMember.objects.filter(is_published=True)

    context = {
        "site_settings": settings_obj,
        "core_values_list": core_values_list,
        "leaders": leaders,
        "page_title": f"About Us | {settings_obj.company_name}",
        "meta_description": (
            f"Learn about {settings_obj.company_name} (CAC: {settings_obj.cac_number}), "
            "our background, vision, mission, leadership, and core values."
        ),
    }
    return render(request, "core/about.html", context)


def contact_view(request):
    settings_obj = SiteSettings.get_solo()

    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            enquiry = form.save()
            messages.success(
                request,
                "Thank you. Your enquiry has been received and our team will respond shortly.",
            )
            return redirect("core:contact")
        else:
            messages.error(
                request,
                "Please review the form below and correct any highlighted fields.",
            )
    else:
        form = EnquiryForm()

    context = {
        "site_settings": settings_obj,
        "form": form,
        "page_title": f"Contact Us | {settings_obj.company_name}",
        "meta_description": f"Get in touch with {settings_obj.company_name} for enquiries, partnerships, and project consultations.",
    }
    return render(request, "core/contact.html", context)


def robots_txt_view(request):
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /panel/",
        "Disallow: /portal/",
        "Disallow: /django-backend-mgmt/",
        f"Sitemap: {request.build_absolute_uri(reverse('sitemap_xml'))}",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")


def sitemap_xml_view(request):
    urls = [
        request.build_absolute_uri(reverse("core:home")),
        request.build_absolute_uri(reverse("core:about")),
        request.build_absolute_uri(reverse("core:contact")),
        request.build_absolute_uri(reverse("portfolio:sector_list")),
        request.build_absolute_uri(reverse("portfolio:service_list")),
        request.build_absolute_uri(reverse("portfolio:project_list")),
    ]

    for sector in Sector.objects.filter(is_published=True):
        urls.append(request.build_absolute_uri(reverse("portfolio:sector_detail", args=[sector.slug])))

    for service in Service.objects.filter(is_published=True, has_detail_page=True):
        urls.append(request.build_absolute_uri(reverse("portfolio:service_detail", args=[service.slug])))

    for project in Project.objects.filter(is_verified=True, is_published=True):
        urls.append(request.build_absolute_uri(reverse("portfolio:project_detail", args=[project.slug])))

    xml_items = "\n".join(
        f"  <url><loc>{loc}</loc></url>" for loc in urls
    )
    xml_doc = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://sitemaps.org">\n'
        f"{xml_items}\n"
        "</urlset>"
    )
    return HttpResponse(xml_doc, content_type="application/xml; charset=utf-8")
