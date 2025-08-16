from django.contrib import admin
from django.urls import path
from drbeer_site.browse.views import browse_home, browse_fetch

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", browse_home, name="home"),
    path("browse/", browse_fetch, name="browse"),
]
