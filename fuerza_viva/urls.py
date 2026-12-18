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
    path("socios/registrar/", views.registrar, name="registrar"),
    path("socios/<int:id>/editar/", views.editar, name="editar"),
    path("socios/<int:id>/eliminar/", views.eliminar, name="eliminar"),
    path("pagos/registrar/", views.registrar_pago, name="registrar_pago"),
    path("pagos/<int:id>/editar/", views.editar_pago, name="editar_pago"),
    path("pagos/<int:id>/eliminar/", views.eliminar_pago, name="eliminar_pago"),
    path("socios/<int:id>/", views.detalle, name="detalle"),
    path("reportes/", views.reportes, name="reportes"),
]
