from django.contrib import admin
from .models import MensajeContacto


@admin.register(MensajeContacto)
class MensajeContactoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'asunto', 'fecha_envio')
    search_fields = ('nombre', 'correo', 'asunto')
    ordering = ('-fecha_envio',)