from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

urlpatterns = [
    path("", views.IndexView.as_view(), name='index'),
    path("graph/", views.GraphView.as_view(), name='graph'),
    path('api/image', views.api_image, name='api_image'),
    path('api/movie', views.api_movie, name='api_movie'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
