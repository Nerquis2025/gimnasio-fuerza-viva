from django.db import models
from django.core.validators import MinValueValidator


class Plan(models.Model):
    nombre = models.CharField(max_length=30, unique=True)
    duracion = models.PositiveIntegerField(help_text="Duración en meses", validators=[MinValueValidator(1)])
    precio = models.DecimalField(max_digits=7, decimal_places=2, validators=[MinValueValidator(0)])

    def __str__(self):
        return self.nombre


class Socio(models.Model):
    nombre = models.CharField(max_length=100)
    cedula = models.CharField(max_length=10, unique=True)
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT)
    inscripcion = models.DateField()

    def __str__(self):
        return self.nombre


class Pago(models.Model):
    socio = models.ForeignKey(Socio, on_delete=models.CASCADE)
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT)
    fecha = models.DateField()
    monto = models.DecimalField(max_digits=7, decimal_places=2, validators=[MinValueValidator(0.01)])

    def __str__(self):
        return f"{self.socio} - {self.fecha}"


class Clase(models.Model):
    actividad = models.CharField(max_length=100, unique=True)
    dias = models.CharField(max_length=80)
    horario = models.CharField(max_length=80)

    def __str__(self):
        return self.actividad


class SolicitudPrueba(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    actividad = models.ForeignKey(Clase, on_delete=models.PROTECT)
    fecha = models.DateField()

    def __str__(self):
        return self.nombre
