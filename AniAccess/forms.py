from django import forms
from datetime import date
from .models import Anime, Usuario, Colaboracion


# ==========================================
# CRUD - FORMULARIOS DE BUSQUEDA
# ==========================================


# 1. BUSCAR ANIME

class BuscarAnimeForm(forms.Form):

    titulo = forms.CharField(
        required=False,
        min_length=2,
        max_length=150
    )

    tipo = forms.CharField(
        required=False,
        min_length=2,
        max_length=50
    )

    anio_estreno = forms.IntegerField(
        label='Año de estreno',
        required=False,
        min_value=1900,
        max_value=2100
    )


# 2. BUSCAR PLATAFORMA

class BuscarPlataformaForm(forms.Form):

    nombre = forms.CharField(
        required=False,
        min_length=2,
        max_length=100
    )

    web = forms.URLField(
        required=False,
        widget=forms.URLInput(attrs={
            'placeholder': 'https://ejemplo.com'
        })
    )

    activa = forms.ChoiceField(
        required=False,
        choices=[
            ('', 'Todas'),
            ('True', 'Activas'),
            ('False', 'Inactivas')
        ]
    )


# 3. BUSCAR USUARIO

class BuscarUsuarioForm(forms.Form):

    nombre_usuario = forms.CharField(
        label='Nombre de usuario',
        required=False,
        min_length=2,
        max_length=50
    )

    email = forms.EmailField(
        required=False
    )

    fecha_nacimiento = forms.DateField(
        label='Fecha de nacimiento',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date'
        })
    )

    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data.get('fecha_nacimiento')

        if fecha and fecha > date.today():
            raise forms.ValidationError(
                "La fecha de nacimiento no puede ser futura."
            )

        return fecha


# 4. BUSCAR VALORACION

class BuscarValoracionForm(forms.Form):

    usuario = forms.ModelChoiceField(
        queryset=Usuario.objects.all(),
        required=False,
        empty_label='Todos los usuarios'
    )

    anime = forms.ModelChoiceField(
        queryset=Anime.objects.all(),
        required=False,
        empty_label='Todos los animes'
    )

    puntuacion = forms.IntegerField(
        label='Puntuación',
        required=False,
        min_value=1,
        max_value=5
    )


# 5. BUSCAR INSIGNIA

class BuscarInsigniaForm(forms.Form):

    nombre = forms.CharField(
        required=False,
        min_length=2,
        max_length=100
    )

    puntos_necesarios = forms.IntegerField(
        required=False,
        min_value=0
    )

    activa = forms.ChoiceField(
        required=False,
        choices=[
            ('', 'Todas'),
            ('True', 'Activas'),
            ('False', 'Inactivas')
        ]
    )


# 6. BUSCAR COLABORACION

class BuscarColaboracionForm(forms.Form):

    titulo = forms.CharField(
        label='Título',
        required=False,
        min_length=2,
        max_length=150
    )

    tipo = forms.ChoiceField(
        required=False,
        choices=[('', 'Todos')] + Colaboracion.TIPOS
    )

    estado = forms.ChoiceField(
        required=False,
        choices=[('', 'Todos')] + Colaboracion.ESTADOS
    )