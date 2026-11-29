from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.db.models import Q
from .models import LugarTuristico, Artesano, MensajeContacto
from .forms import LugarTuristicoForm, ArtesanoForm, MensajeContactoForm


def inicio(request):
    lugares_destacados = LugarTuristico.objects.filter(destacado=True)[:4]
    return render(
        request,
        "web/inicio.html",
        {
            "lugares_destacados": lugares_destacados,
            "seccion_activa": "inicio",
        },
    )


def tradiciones(request):
    return render(request, "web/tradiciones.html", {"seccion_activa": "tradiciones"})


def textiles(request):
    return render(request, "web/textiles.html", {"seccion_activa": "textiles"})

@login_required
def gastronomia(request):
    return render(request, "web/gastronomia.html", {"seccion_activa": "gastronomia"})

@login_required
def artesanias(request):
    return render(request, "web/artesanias.html", {"seccion_activa": "artesanias"})


def ubicacion(request):
    return render(request, "web/ubicacion.html", {"seccion_activa": "ubicacion"})


def turismo(request):
    query = request.GET.get("q", "").strip()
    categoria = request.GET.get("categoria", "").strip()

    lugares = LugarTuristico.objects.all()
    if query:
        lugares = lugares.filter(
            Q(nombre__icontains=query)
            | Q(descripcion__icontains=query)
            | Q(ubicacion__icontains=query)
        )
    if categoria:
        lugares = lugares.filter(categoria=categoria)

    return render(
        request,
        "web/turismo.html",
        {
            "lugares": lugares,
            "query": query,
            "categoria_actual": categoria,
            "categorias": LugarTuristico.CATEGORIAS,
            "seccion_activa": "turismo",
        },
    )

@login_required
@permission_required("web.add_lugar_turistico", raise_exception=True)
def lugar_crear(request):
    if request.method == "POST":
        form = LugarTuristicoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Lugar turístico agregado correctamente.")
            return redirect("turismo")
    else:
        form = LugarTuristicoForm()
    return render(
        request,
        "web/lugar_form.html",
        {"form": form, "titulo": "Agregar Lugar Turístico", "seccion_activa": "turismo"},
    )

@login_required
@permission_required("web.change_lugarturistico", raise_exception=True)
def lugar_editar(request, pk):
    lugar = get_object_or_404(LugarTuristico, pk=pk)
    if request.method == "POST":
        form = LugarTuristicoForm(request.POST, request.FILES, instance=lugar)
        if form.is_valid():
            form.save()
            messages.success(request, "Lugar turístico actualizado correctamente.")
            return redirect("turismo")
    else:
        form = LugarTuristicoForm(instance=lugar)
    return render(
        request,
        "web/lugar_form.html",
        {"form": form, "titulo": f"Editar: {lugar.nombre}", "seccion_activa": "turismo"},
    )

@login_required
@permission_required("web.delete_lugar_turistico", raise_exception=True)
def lugar_eliminar(request, pk):
    lugar = get_object_or_404(LugarTuristico, pk=pk)
    if request.method == "POST":
        lugar.delete()
        messages.success(request, "Lugar turístico eliminado.")
        return redirect("turismo")
    return render(
        request,
        "web/lugar_confirmar_eliminar.html",
        {"lugar": lugar, "seccion_activa": "turismo"},
    )


def artesanos(request):
    if request.method == "POST":
        form = ArtesanoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Artesano registrado y guardado correctamente!")
            return redirect("artesanos")
    else:
        form = ArtesanoForm()

    lista_artesanos = Artesano.objects.all()
    return render(
        request,
        "web/artesanos.html",
        {
            "form": form,
            "artesanos": lista_artesanos,
            "seccion_activa": "artesanos",
        },
    )


def artesano_eliminar(request, pk):
    artesano = get_object_or_404(Artesano, pk=pk)
    if request.method == "POST":
        artesano.delete()
        messages.success(request, "Registro de artesano eliminado.")
    return redirect("artesanos")


def contacto(request):
    if request.method == "POST":
        form = MensajeContactoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Mensaje enviado y guardado correctamente!")
            return redirect("contacto")
    else:
        form = MensajeContactoForm()

    mensajes_recientes = MensajeContacto.objects.all()[:6]
    return render(
        request,
        "web/contacto.html",
        {
            "form": form,
            "mensajes_recientes": mensajes_recientes,
            "seccion_activa": "contacto",
        },
    )
