"""URL configuration for product_website project."""
from django.contrib import admin
from django.urls import path, re_path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.vue_index, name="vue_index"),
    path("AGENTS.md", views.agents_md, name="agents_md"),
    path("api/contracts/", views.api_contracts, name="api_contracts"),
    re_path(r"^static/(?P<path>.+)$", views.static_serve_QQ999, name="static_serve"),
]
