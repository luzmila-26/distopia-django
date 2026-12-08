
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from catalogo.models import Obra, Personaje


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

    return render(request, 'app1/index.html', {
        'obras': obras
    })


def contacto(request):
    return render(request, 'app1/contacto.html')


def registrarme(request):
    return render(request, 'app1/registro.html')


def iniciar_sesion(request):
    return redirect('inicio')


def cerrar_sesion(request):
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


def favoritos(request):
    ids_favoritos = request.session.get('favoritos', [])

    obras_favoritas = Obra.objects.filter(
        id__in=ids_favoritos
    )

    return render(request, 'app1/favoritos.html', {
        'obras_favoritas': obras_favoritas
    })

@require_POST
def agregar_favorito(request, obra_id):
    get_object_or_404(Obra, id=obra_id)

    ids_favoritos = request.session.get('favoritos', [])

    if obra_id not in ids_favoritos:
        ids_favoritos.append(obra_id)

    request.session['favoritos'] = ids_favoritos

    return redirect('inicio')


@require_POST
def quitar_favorito(request, obra_id):
    ids_favoritos = request.session.get('favoritos', [])

    if obra_id in ids_favoritos:
        ids_favoritos.remove(obra_id)

    request.session['favoritos'] = ids_favoritos

    return redirect('favoritos')
from catalogo.models import Resena

@require_POST
def agregar_resena(request, obra_id):
    obra = get_object_or_404(Obra, id=obra_id)

    puntuacion = request.POST.get('puntuacion')
    comentario = request.POST.get('comentario', '').strip()

    if puntuacion and puntuacion.isdigit() and 1 <= int(puntuacion) <= 5 and comentario:
        Resena.objects.create(
            obra=obra,
            puntuacion=int(puntuacion),
            comentario=comentario
        )

    return redirect('ver_resenas', obra_id=obra.id)

def ver_resenas(request, obra_id):
    obra = get_object_or_404(Obra, id=obra_id)
    resenas = Resena.objects.filter(obra=obra).order_by('-fecha_publicacion')

    return render(request, 'app1/resenas.html', {
        'obra': obra,
        'resenas': resenas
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
