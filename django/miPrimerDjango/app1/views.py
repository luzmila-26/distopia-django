from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from catalogo.models import Obra, Personaje, Resena, Favorito
from app1.models import MensajeContacto
from app1.forms import ContactoForm, ResenaForm
from django.contrib.auth.forms import AuthenticationForm


def index(request):
    obras = {
        'hunger_games': Obra.objects.filter(
            titulo__iexact='Los Juegos del Hambre'
        ).first(),
        'walking_dead': Obra.objects.filter(
            titulo__iexact='Los muertos vivientes'
        ).first(),
        'maze_runner': Obra.objects.filter(
            titulo__iexact='El corredor del laberinto'
        ).first(),
        'vampire_diaries': Obra.objects.filter(
            titulo__iexact='Los diarios vampíricos'
        ).first(),
        'divergent': Obra.objects.filter(
            titulo__iexact='divergente'
        ).first(),
    }

    return render(request, 'app1/index.html', {'obras': obras})



def contacto(request):
    if request.method == 'POST':
        formulario = ContactoForm(request.POST)

        if formulario.is_valid():
            MensajeContacto.objects.create(
                nombre=formulario.cleaned_data['nombre'],
                correo=formulario.cleaned_data['correo'],
                asunto=formulario.cleaned_data['asunto'],
                mensaje=formulario.cleaned_data['mensaje']
            )

            messages.success(
                request,
                '¡Tu mensaje se envió correctamente!'
            )
            return redirect('contacto')
    else:
        formulario = ContactoForm()

    return render(request, 'app1/contacto.html', {
        'formulario': formulario
    })


def registrarme(request):
    if request.method == 'POST':
        formulario = UserCreationForm(request.POST)

        if formulario.is_valid():
            usuario = formulario.save()
            login(request, usuario)
            messages.success(
                request, f"¡Bienvenida, {usuario.username}! Ya sos parte de Distopía."
            )

            return redirect('inicio')
    else:
        formulario = UserCreationForm()

    return render(request, 'app1/registro.html', {
        'formulario': formulario
    })


def iniciar_sesion(request):
    formulario = AuthenticationForm(request, data=request.POST or None)

    if request.method == 'POST':
        if formulario.is_valid():
            usuario = formulario.get_user()
            login(request, usuario)

            messages.success(
                request,
                f"¡Hola de Nuevo, {usuario.username}! Navega por Distopía."
            )
            return redirect('inicio')

        messages.error(request, 'Mmmmm....Revisá los datos ingresados.')

    return render(
        request,
        'app1/Formulario.html',
        {'formulario': formulario}
    )

def cerrar_sesion(request):
    logout(request)
    return redirect('inicio')


def divergente(request):
    return render(request, 'app1/Divergent.html')


def hunger_games(request):
    return render(request, 'app1/the-hunger-games.html')


def maze_runner(request):
    return render(request, 'app1/the-maze-runner.html')


def vampire_diaries(request):
    return render(request, 'app1/the-vampire-diaries.html')


def walking_dead(request):
    return render(request, 'app1/walking-dead.html')


def buscar_historias(request):
    from django.db.models import Q

    consulta = request.GET.get('q', '').strip()

    resultados = Obra.objects.filter(
        Q(titulo__icontains=consulta) |
        Q(descripcion__icontains=consulta) |
        Q(categoria__icontains=consulta)
    ) if consulta else Obra.objects.none()

    return render(request, 'app1/index.html', {
        'resultados': resultados,
        'consulta': consulta
    })


@login_required(login_url='iniciar_sesion')
def favoritos(request):
    favoritos_usuario = Favorito.objects.filter(
        usuario=request.user
    ).select_related('obra')

    obras_favoritas = [favorito.obra for favorito in favoritos_usuario]

    return render(request, 'app1/favoritos.html', {
        'obras_favoritas': obras_favoritas
    })


@login_required(login_url='iniciar_sesion')
@require_POST
def agregar_favorito(request, obra_id):
    obra = get_object_or_404(Obra, id=obra_id)

    Favorito.objects.get_or_create(
        usuario=request.user,
        obra=obra
    )

    return redirect('inicio')


@login_required(login_url='iniciar_sesion')
@require_POST
def quitar_favorito(request, obra_id):
    favorito = get_object_or_404(
        Favorito,
        usuario=request.user,
        obra_id=obra_id
    )

    favorito.delete()

    return redirect('favoritos')



@login_required(login_url='iniciar_sesion')
@require_POST
def agregar_resena(request, obra_id):
    obra = get_object_or_404(Obra, id=obra_id)

    formulario = ResenaForm(request.POST)

    if formulario.is_valid():

        if Resena.objects.filter(
            usuario=request.user,
            obra=obra
        ).exists():
            messages.error(
                request,
                'Ya publicaste una reseña para esta obra.'
            )
            return redirect('ver_resenas', obra_id=obra.id)

        resena = formulario.save(commit=False)
        resena.obra = obra
        resena.usuario = request.user
        resena.save()

        messages.success(
            request,
            '¡Tu reseña ya se publicó correctamente!'
        )

    else:
        for campo, errores in formulario.errors.items():
            for error in errores:
                messages.error(request, error)

    return redirect('ver_resenas', obra_id=obra.id)



def ver_resenas(request, obra_id):
    obra = get_object_or_404(Obra, id=obra_id)

    resenas = Resena.objects.filter(
        obra=obra
    ).order_by('-fecha_publicacion')

    formulario = ResenaForm()

    return render(request, 'app1/resenas.html', {
        'obra': obra,
        'resenas': resenas,
        'formulario': formulario
    })



def lista_resenas(request):
    obras = Obra.objects.all()

    return render(request, 'app1/lista_resenas.html', {
        'obras': obras
    })


def lista_personajes(request):
    personajes = Personaje.objects.select_related('obra').all()

    return render(request, 'app1/personajes1.html', {
        'personajes': personajes
    })
