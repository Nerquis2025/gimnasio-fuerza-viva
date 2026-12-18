from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from .models import Plan, Socio, Pago, Clase


def inicio(request):
    socios = Socio.objects.select_related("plan").order_by("nombre")
    return render(request, "gimnasio/index.html", {"socios": socios})


def planes(request):
    return render(request, "gimnasio/planes.html", {"planes": Plan.objects.order_by("duracion")})


def clases(request):
    return render(request, "gimnasio/clases.html", {"clases": Clase.objects.all()})


def clase_prueba(request):
    return render(request, "gimnasio/clase-prueba.html")


def socios(request):
    return render(request, "gimnasio/socios.html", {
        "socios": Socio.objects.select_related("plan").order_by("nombre"),
        "pagos": Pago.objects.select_related("socio", "plan").order_by("-fecha"),
    })


def detalle(request, id):
    socio = get_object_or_404(Socio, pk=id)
    return render(request, "gimnasio/detalle.html", {"socio": socio})


def reportes(request):
    planes = Plan.objects.annotate(cantidad=Count("socio")).order_by("duracion")
    return render(request, "gimnasio/reportes.html", {"planes": planes, "total": Socio.objects.count()})
