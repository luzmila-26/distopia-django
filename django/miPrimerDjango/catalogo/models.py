
from django.db import models
from django.contrib.auth.models import User


class Obra(models.Model):
    CATEGORIAS = [
        ('distopia', 'Distopía'),
        ('terror', 'Terror'),
        ('fantasia', 'Fantasía'),
        ('drama', 'Drama'),
    ]

    titulo = models.CharField(max_length=150)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=30, choices=CATEGORIAS)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo


class Personaje(models.Model):
    obra = models.ForeignKey(
        Obra,
        on_delete=models.CASCADE,
        related_name='personajes'
    )
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()

    def __str__(self):
        return self.nombre


class Favorito(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    obra = models.ForeignKey(Obra, on_delete=models.CASCADE)
    fecha_agregado = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('usuario', 'obra')

    def __str__(self):
        return f'{self.usuario.username} - {self.obra.titulo}'


class Resena(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    obra = models.ForeignKey(
        Obra,
        on_delete=models.CASCADE
    )
    puntuacion = models.PositiveSmallIntegerField()
    comentario = models.TextField()
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('usuario', 'obra')

    def __str__(self):
        nombre_usuario = self.usuario.username if self.usuario else 'Usuario'
        return f'{nombre_usuario} - {self.obra.titulo}'