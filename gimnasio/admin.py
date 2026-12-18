from django.contrib import admin
from .models import Plan, Socio, Pago, Clase, SolicitudPrueba


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("nombre", "duracion", "precio")


@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    list_display = ("nombre", "cedula", "plan", "inscripcion")


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ("socio", "plan", "fecha", "monto")


@admin.register(Clase)
class ClaseAdmin(admin.ModelAdmin):
    list_display = ("actividad", "dias", "horario")


@admin.register(SolicitudPrueba)
class SolicitudPruebaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "actividad", "fecha")
