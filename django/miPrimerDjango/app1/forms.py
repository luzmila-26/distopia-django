
from django import forms
from catalogo.models import Resena


class ContactoForm(forms.Form):
    nombre = forms.CharField(
        max_length=100,
        required=True
    )
    correo = forms.EmailField(
        required=True
    )
    asunto = forms.CharField(
        max_length=150,
        required=True
    )
    mensaje = forms.CharField(
        required=True,
        widget=forms.Textarea
    )


class ResenaForm(forms.ModelForm):
    puntuacion = forms.IntegerField(
        min_value=1,
        max_value=5,
        required=True
    )

    comentario = forms.CharField(
        required=True,
        widget=forms.Textarea
    )

    class Meta:
        model = Resena
        fields = ['puntuacion', 'comentario']
        
    def clean_comentario(self):
        comentario = self.cleaned_data.get('comentario', '').strip()

        if len(comentario) < 10:
            raise forms.ValidationError(
                'La reseña debe tener al menos 10 caracteres.'
            )

        return comentario
