from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('cases/', include('cases.urls')),
    path('documents/', include('documents.urls')),
    path('deadlines/', include('deadlines.urls')),
    path('parties/', include('parties.urls')),
    path('reports/', include('reports.urls')),
    path('dashboard/', include('cases.dashboard_urls')),
    path('', lambda request: redirect('dashboard')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
