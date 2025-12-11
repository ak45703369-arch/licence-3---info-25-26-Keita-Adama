from django.urls import path, include
from django.contrib import admin
from django.views.generic import TemplateView
from django.urls import re_path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("contact.html", TemplateView.as_view(template_name="contact.html")),
    path("about-us.html", TemplateView.as_view(template_name="about-us.html")),
    path("gallery.html", TemplateView.as_view(template_name="gallery.html")),
    path("our-services.html", TemplateView.as_view(template_name="our-services.html")),
    path("services-detail.html", TemplateView.as_view(template_name="services-detail.html")),
    path("blog.html", TemplateView.as_view(template_name="blog.html")),
    path("pricing.html", TemplateView.as_view(template_name="pricing.html")),
    path("", include("contact.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
