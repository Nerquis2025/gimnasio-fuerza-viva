from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .forms import SocioForm, PagoForm, SolicitudPruebaForm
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
    if request.method == "POST":
        form = SolicitudPruebaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Solicitud registrada.")
            return redirect("clase_prueba")
    else:
        form = SolicitudPruebaForm()
    return render(request, "gimnasio/clase-prueba.html", {"form": form})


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


def registrar(request):
    if request.method == "POST":
        form = SocioForm(request.POST)
        if form.is_valid():
            socio = form.save()
            return redirect("detalle", id=socio.id)
    else:
        form = SocioForm()
    return render(request, "gimnasio/formulario.html", {"form": form, "titulo": "Registrar socio"})


def editar(request, id):
    socio = get_object_or_404(Socio, pk=id)
    if request.method == "POST":
        form = SocioForm(request.POST, instance=socio)
        if form.is_valid():
            form.save()
            return redirect("detalle", id=socio.id)
    else:
        form = SocioForm(instance=socio)
    return render(request, "gimnasio/formulario.html", {"form": form, "titulo": "Editar socio"})


def eliminar(request, id):
    socio = get_object_or_404(Socio, pk=id)
    if request.method == "POST":
        socio.delete()
        return redirect("socios")
    return render(request, "gimnasio/confirmar_eliminar.html", {
        "objeto": socio, "aviso": "También se eliminarán sus pagos asociados."
    })


def registrar_pago(request):
    if request.method == "POST":
        form = PagoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("socios")
    else:
        form = PagoForm()
    return render(request, "gimnasio/formulario.html", {"form": form, "titulo": "Registrar pago"})


def editar_pago(request, id):
    pago = get_object_or_404(Pago, pk=id)
    if request.method == "POST":
        form = PagoForm(request.POST, instance=pago)
        if form.is_valid():
            form.save()
            return redirect("socios")
    else:
        form = PagoForm(instance=pago)
    return render(request, "gimnasio/formulario.html", {"form": form, "titulo": "Editar pago"})


def eliminar_pago(request, id):
    pago = get_object_or_404(Pago, pk=id)
    if request.method == "POST":
        pago.delete()
        return redirect("socios")
    return render(request, "gimnasio/confirmar_eliminar.html", {"objeto": pago})
