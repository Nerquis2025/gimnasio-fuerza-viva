from django import forms
from .models import Socio, Pago, SolicitudPrueba


class SocioForm(forms.ModelForm):
    class Meta:
        model = Socio
        fields = ["nombre", "cedula", "plan", "inscripcion"]
        widgets = {"inscripcion": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})}

    def clean_cedula(self):
        cedula = self.cleaned_data["cedula"]
        if len(cedula) != 10 or not cedula.isascii() or not cedula.isdigit():
            raise forms.ValidationError("La cédula debe contener 10 dígitos.")
        return cedula


class PagoForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ["socio", "plan", "fecha", "monto"]
        widgets = {"fecha": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})}


class SolicitudPruebaForm(forms.ModelForm):
    class Meta:
        model = SolicitudPrueba
        fields = ["nombre", "correo", "telefono", "actividad", "fecha"]
        widgets = {"fecha": forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})}
