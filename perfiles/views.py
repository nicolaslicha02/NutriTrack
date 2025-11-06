from django.shortcuts import render, get_object_or_404
from .models import Perfil


def perfil_detalle(request, perfil_id):
    perfil = get_object_or_404(Perfil, id=perfil_id)

    contexto = {
        "perfil": perfil,
    }

    return render(request, "perfiles/perfil_detalle.html", contexto)
