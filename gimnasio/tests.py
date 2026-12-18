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
