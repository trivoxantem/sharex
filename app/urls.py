from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name='home'),
    path('send/', views.send_file, name='send'),
    path('receive/', views.receive_file, name='receive'),
    path('generate-link/', views.generate_link, name='generate_link'),  # optional feature
    path('download/<uuid:uuid>/', views.download_link, name='download_link'),
]
