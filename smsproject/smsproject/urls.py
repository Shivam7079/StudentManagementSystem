"""
URL configuration for smsproject project.

The `urlpatterns` list routes URLs to views.
"""

from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    # Admin Panel
    path('admin/', admin.site.urls),

    # Student App URLs
    path('', include('studentapp.urls')),

]


# Media Files
if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )