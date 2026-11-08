from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('django-admin/', admin.site.urls), # Built-in database manager for testing
    path('', include('gestion.urls')),      # Your SONformation routes
]