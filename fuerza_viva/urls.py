from django.contrib import admin
from django.urls import path
from gimnasio import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.inicio, name="inicio"),
    path("planes/", views.planes, name="planes"),
    path("clases/", views.clases, name="clases"),
    path("clase-prueba/", views.clase_prueba, name="clase_prueba"),
    path("socios/", views.socios, name="socios"),
    path("socios/<int:id>/", views.detalle, name="detalle"),
    path("reportes/", views.reportes, name="reportes"),
]
