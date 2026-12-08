
from django.contrib import admin
from .models import Obra, Personaje, Favorito, Resena


@admin.register(Obra)
class ObraAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'fecha_creacion')
    search_fields = ('titulo',)
    list_filter = ('categoria',)


@admin.register(Personaje)
class PersonajeAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'obra')
    search_fields = ('nombre',)
    list_filter = ('obra',)


@admin.register(Favorito)
class FavoritoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'obra', 'fecha_agregado')
    list_filter = ('obra',)


@admin.register(Resena)
class ResenaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'obra', 'puntuacion', 'fecha_publicacion')
    list_filter = ('puntuacion', 'obra')
    search_fields = ('comentario',)
