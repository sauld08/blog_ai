"""Root URL configuration.
Incluye las URLs de la app blog y las vistas de administración.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Registrar las vistas de autenticación de Django al nivel del proyecto
    # Esto hace que las rutas 'login' y 'logout' estén disponibles sin namespace
    path('', include('django.contrib.auth.urls')),
    # Incluir las URLs de la app blog con su namespace
    path('', include(('blog.urls', 'blog'), namespace='blog')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
