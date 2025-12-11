from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("", include("ticketapp.urls")),  # Connects your app
    path("admin/", admin.site.urls),
]

