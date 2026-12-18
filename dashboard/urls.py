from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.overview_view, name="overview"),
    path("settings/", views.site_settings_view, name="site_settings"),
    # Sectors
    path("sectors/", views.sector_manage_list_view, name="sector_list"),
    path("sectors/new/", views.sector_create_view, name="sector_create"),
    path("sectors/<int:pk>/edit/", views.sector_edit_view, name="sector_edit"),
    path("sectors/<int:pk>/delete/", views.sector_delete_view, name="sector_delete"),
    # Services
    path("services/", views.service_manage_list_view, name="service_list"),
    path("services/new/", views.service_create_view, name="service_create"),
    path("services/<int:pk>/edit/", views.service_edit_view, name="service_edit"),
    path("services/<int:pk>/delete/", views.service_delete_view, name="service_delete"),
    # Projects
    path("projects/", views.project_manage_list_view, name="project_list"),
    path("projects/new/", views.project_create_view, name="project_create"),
    path("projects/<int:pk>/edit/", views.project_edit_view, name="project_edit"),
    path("projects/<int:pk>/delete/", views.project_delete_view, name="project_delete"),
    # Enquiries
    path("enquiries/", views.enquiry_list_view, name="enquiry_list"),
    path(
        "enquiries/<int:pk>/toggle-handled/",
        views.enquiry_toggle_handled_view,
        name="enquiry_toggle_handled",
    ),
    # Leadership
    path("leadership/", views.leadership_list, name="leadership_list"),
    path("leadership/new/", views.leadership_create, name="leadership_create"),
    path("leadership/<int:pk>/edit/", views.leadership_edit, name="leadership_edit"),
    path("leadership/<int:pk>/delete/", views.leadership_delete, name="leadership_delete"),
    # Partners
    path("partners/", views.partner_list, name="partner_list"),
    path("partners/new/", views.partner_create, name="partner_create"),
    path("partners/<int:pk>/edit/", views.partner_edit, name="partner_edit"),
    path("partners/<int:pk>/delete/", views.partner_delete, name="partner_delete"),
]
