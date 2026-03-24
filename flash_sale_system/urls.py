

from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('store.urls')),
    # This maps the empty path http://127.0.0.1:8000/ to your index.html
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
]