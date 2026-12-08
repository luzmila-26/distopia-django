
from django.urls import path
from app1 import views

urlpatterns = [
    path('', views.index, name='inicio'),
    path('contacto/', views.contacto, name='contacto'),
    path('registro/', views.registrarme, name='registrarme'),
    path('iniciar-sesion/', views.iniciar_sesion, name='iniciar_sesion'),
    path('cerrar-sesion/', views.cerrar_sesion, name='cerrar_sesion'),
    path('Divergent/', views.divergente, name='divergente'),
    path('the-hunger-games/', views.hunger_games, name='the-hunger-games'),
    path('the-maze-runner/', views.maze_runner, name='the-maze-runner'),
    path('the-vampire-diaries/', views.vampire_diaries, name='the-vampire-diaries'),
    path('walking-dead/', views.walking_dead, name='walking-dead'),
    path('buscar/', views.buscar_historias, name='buscar_historias'),
    path('favoritos/', views.favoritos, name='favoritos'),
    path('favoritos/agregar/<int:obra_id>/', views.agregar_favorito, name='agregar_favorito'),
    path('favoritos/quitar/<int:obra_id>/', views.quitar_favorito, name='quitar_favorito'),
    path('resenas/agregar/<int:obra_id>/', views.agregar_resena, name='agregar_resena'),
    path('resenas/<int:obra_id>/', views.ver_resenas, name='ver_resenas'),
    path('resenas/', views.lista_resenas, name='lista_resenas'),
    path('personajes1/', views.lista_personajes, name='lista_personajes'),
]
