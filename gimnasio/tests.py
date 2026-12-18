from django.test import TestCase
from django.urls import reverse
from .models import Socio


class PaginasTests(TestCase):
    fixtures = ["datos_prueba"]

    def test_paginas(self):
        for nombre in ("inicio", "planes", "clases", "clase_prueba", "socios", "reportes"):
            with self.subTest(pagina=nombre):
                self.assertEqual(self.client.get(reverse(nombre)).status_code, 200)

    def test_lista(self):
        socio = Socio.objects.first()
        self.assertContains(self.client.get(reverse("inicio")), socio.nombre)
        self.assertContains(self.client.get(reverse("socios")), socio.nombre)

    def test_detalle(self):
        self.assertEqual(self.client.get(reverse("detalle", args=[1])).status_code, 200)
        self.assertEqual(self.client.get(reverse("detalle", args=[999999])).status_code, 404)

    def test_reporte(self):
        respuesta = self.client.get(reverse("reportes"))
        self.assertEqual(respuesta.context["total"], 3)
        self.assertEqual(sum(p.cantidad for p in respuesta.context["planes"]), 3)


class CrudTests(TestCase):
    fixtures = ["datos_prueba"]

    def datos(self, **cambios):
        datos = {"nombre": "Nuevo socio ficticio", "cedula": "0000000010",
                 "plan": 1, "inscripcion": "2026-12-17"}
        datos.update(cambios)
        return datos

    def test_registrar(self):
        respuesta = self.client.post(reverse("registrar"), self.datos())
        socio = Socio.objects.get(cedula="0000000010")
        self.assertRedirects(respuesta, reverse("detalle", args=[socio.id]))

    def test_editar(self):
        respuesta = self.client.post(reverse("editar", args=[1]), self.datos(cedula="0000000001"))
        self.assertRedirects(respuesta, reverse("detalle", args=[1]))
        self.assertEqual(Socio.objects.get(pk=1).nombre, "Nuevo socio ficticio")

    def test_eliminar_solo_post(self):
        url = reverse("eliminar", args=[2])
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertTrue(Socio.objects.filter(pk=2).exists())
        self.assertRedirects(self.client.post(url), reverse("socios"))
        self.assertFalse(Socio.objects.filter(pk=2).exists())

    def test_cedula_duplicada(self):
        respuesta = self.client.post(reverse("registrar"), self.datos(cedula="0000000001"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("cedula", respuesta.context["form"].errors)
        self.assertEqual(Socio.objects.count(), 3)

    def test_cedula_invalida(self):
        respuesta = self.client.post(reverse("registrar"), self.datos(cedula="abc"))
        self.assertContains(respuesta, "La cédula debe contener 10 dígitos.")

    def test_csrf(self):
        from django.test import Client
        cliente = Client(enforce_csrf_checks=True)
        self.assertContains(cliente.get(reverse("registrar")), "csrfmiddlewaretoken")
        self.assertEqual(cliente.post(reverse("registrar"), self.datos()).status_code, 403)

    def test_pagos(self):
        from .models import Pago
        datos = {"socio": 1, "plan": 1, "fecha": "2026-12-17", "monto": "25.00"}
        self.assertRedirects(self.client.post(reverse("registrar_pago"), datos), reverse("socios"))
        pago = Pago.objects.latest("pk")
        datos["monto"] = "26.00"
        self.assertRedirects(self.client.post(reverse("editar_pago", args=[pago.pk]), datos), reverse("socios"))
        pago.refresh_from_db()
        self.assertEqual(str(pago.monto), "26.00")
        self.client.get(reverse("eliminar_pago", args=[pago.pk]))
        self.assertTrue(Pago.objects.filter(pk=pago.pk).exists())
        self.client.post(reverse("eliminar_pago", args=[pago.pk]))
        self.assertFalse(Pago.objects.filter(pk=pago.pk).exists())

    def test_solicitud_prueba(self):
        from .models import SolicitudPrueba
        datos = {"nombre": "Visitante de prueba", "correo": "prueba@example.test",
                 "telefono": "0000000000", "actividad": 1, "fecha": "2027-01-01"}
        self.assertRedirects(self.client.post(reverse("clase_prueba"), datos), reverse("clase_prueba"))
        self.assertTrue(SolicitudPrueba.objects.filter(nombre="Visitante de prueba").exists())
