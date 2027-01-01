"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from core import views as core_views
from django.urls import re_path
from core.views import domain_not_found

urlpatterns = [
    # Catch everything, including the homepage
    re_path(r'^.*$', domain_not_found),
    path("django-backend-mgmt/", admin.site.urls),
    path("portal/", include("accounts.urls")),
    path("panel/", include("dashboard.urls")),
    path("robots.txt", core_views.robots_txt_view, name="robots_txt"),
    path("sitemap.xml", core_views.sitemap_xml_view, name="sitemap_xml"),
    path("", include("core.urls")),
    path("", include("portfolio.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
