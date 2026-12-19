from django.urls import path
from . import views

app_name = "portfolio"

urlpatterns = [
    path("sectors/", views.sector_list_view, name="sector_list"),
    path("sectors/<slug:slug>/", views.sector_detail_view, name="sector_detail"),
    path("services/", views.service_list_view, name="service_list"),
    path("services/<slug:slug>/", views.service_detail_view, name="service_detail"),
    path("projects/", views.project_list_view, name="project_list"),
    path("projects/<slug:slug>/", views.project_detail_view, name="project_detail"),
    path("leadership/", views.leadership_list_view, name="leadership_list"),
    path("partners/", views.partner_list_view, name="partner_list"),
        path("leadership/", views.leadership_list_view, name="leadership_list"),
    path("leadership/<slug:slug>/", views.leadership_detail_view, name="leadership_detail"),

]