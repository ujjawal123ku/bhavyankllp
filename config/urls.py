from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

admin.site.site_header = "Bhavyank Global Exim LLP"
admin.site.site_title = "Site admin"
admin.site.index_title = "Manage products, categories and blog"
admin.site.enable_nav_sidebar = False

urlpatterns = [path(settings.ADMIN_URL, admin.site.urls), path("", include("core.urls"))]
# Uploaded images. Fine for a small site; for heavy traffic let nginx serve /media/ and set DJANGO_SERVE_MEDIA=0.
if settings.DEBUG or settings.SERVE_MEDIA:
    urlpatterns += [re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT})]
