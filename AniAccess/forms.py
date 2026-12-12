from django import forms
from datetime import date
from .models import Anime, Plataforma, Usuario, Valoracion, Insignia, Colaboracion


# ==========================================
# CRUD - FORMULARIOS DE ACTUALIZACION
# ==========================================


# 1. ACTUALIZAR ANIME

class ActualizarAnimeForm(forms.ModelForm):

    class Meta:
        model = Anime

        fields = [
            'titulo', 'titulo_original', 'sinopsis',
            'anio_estreno', 'num_episodios', 'tipo',
            'estado', 'imagen', 'usuarios_favoritos'
        ]

        widgets = {
            'sinopsis': forms.Textarea(attrs={'rows': 4})
        }

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo']

        if len(titulo.strip()) < 3:
            raise forms.ValidationError(
                "El título debe tener al menos 3 caracteres."
            )

        return titulo.strip()

    def clean_sinopsis(self):
        sinopsis = self.cleaned_data['sinopsis']

        if len(sinopsis.strip()) < 10:
            raise forms.ValidationError(
                "La sinopsis debe tener al menos 10 caracteres."
            )

        return sinopsis.strip()

    def clean_imagen(self):
        imagen = self.cleaned_data.get('imagen')

        if imagen and imagen.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "La imagen no puede superar los 5 MB."
            )

        return imagen


# 2. ACTUALIZAR PLATAFORMA

class ActualizarPlataformaForm(forms.ModelForm):

    class Meta:
        model = Plataforma

        fields = [
            'nombre', 'descripcion', 'web', 'logo', 'activa'
        ]

        widgets = {
            'web': forms.URLInput(attrs={
                'placeholder': 'https://ejemplo.com'
            })
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']

        if len(nombre.strip()) < 2:
            raise forms.ValidationError(
                "El nombre debe tener al menos 2 caracteres."
            )

        return nombre.strip()

    def clean_descripcion(self):
        descripcion = self.cleaned_data['descripcion']

        if len(descripcion.strip()) < 10:
            raise forms.ValidationError(
                "La descripción debe tener al menos 10 caracteres."
            )

        return descripcion.strip()

    def clean_logo(self):
        logo = self.cleaned_data.get('logo')

        if logo and logo.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "El logo no puede superar los 5 MB."
            )

        return logo


# 3. ACTUALIZAR USUARIO

class ActualizarUsuarioForm(forms.ModelForm):

    class Meta:
        model = Usuario

        fields = [
            'nombre_usuario', 'email',
            'fecha_nacimiento', 'activo'
        ]

        widgets = {
            'fecha_nacimiento': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            )
        }

    def clean_nombre_usuario(self):
        nombre = self.cleaned_data['nombre_usuario']

        if len(nombre.strip()) < 3:
            raise forms.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )

        return nombre.strip()

    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data.get('fecha_nacimiento')

        if fecha and fecha > date.today():
            raise forms.ValidationError(
                "La fecha de nacimiento no puede ser futura."
            )

        return fecha


# 4. ACTUALIZAR VALORACION

class ActualizarValoracionForm(forms.ModelForm):

    class Meta:
        model = Valoracion

        fields = [
            'usuario', 'anime', 'puntuacion',
            'comentario', 'subtitulos_valoracion',
            'audio_valoracion', 'accesibilidad_general',
            'precision_accesibilidad', 'visible'
        ]

        widgets = {
            'puntuacion': forms.NumberInput(
                attrs={'min': 1, 'max': 5}
            )
        }

    def clean_puntuacion(self):
        puntuacion = self.cleaned_data['puntuacion']

        if puntuacion < 1 or puntuacion > 5:
            raise forms.ValidationError(
                "La puntuación debe estar entre 1 y 5."
            )

        return puntuacion

    def clean_audio_valoracion(self):
        audio = self.cleaned_data['audio_valoracion']

        if audio < 1 or audio > 5:
            raise forms.ValidationError(
                "La valoración del audio debe estar entre 1 y 5."
            )

        return audio


# 5. ACTUALIZAR INSIGNIA

class ActualizarInsigniaForm(forms.ModelForm):

    class Meta:
        model = Insignia

        fields = [
            'nombre', 'descripcion', 'icono',
            'puntos_necesarios', 'colaboraciones_necesarias',
            'activa'
        ]

        widgets = {
            'activa': forms.CheckboxInput()
        }

    def clean_nombre(self):
        nombre = self.cleaned_data['nombre']

        if len(nombre.strip()) < 3:
            raise forms.ValidationError(
                "El nombre debe tener al menos 3 caracteres."
            )

        return nombre.strip()

    def clean_descripcion(self):
        descripcion = self.cleaned_data['descripcion']

        if len(descripcion.strip()) < 10:
            raise forms.ValidationError(
                "La descripción debe tener al menos 10 caracteres."
            )

        return descripcion.strip()

    def clean_icono(self):
        icono = self.cleaned_data.get('icono')

        if icono and icono.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                "El icono no puede superar los 5 MB."
            )

        return icono


# 6. ACTUALIZAR COLABORACION

class ActualizarColaboracionForm(forms.ModelForm):

    class Meta:
        model = Colaboracion

        fields = [
            'voluntario', 'titulo', 'descripcion',
            'tipo', 'estado', 'fecha_inicio',
            'fecha_finalizacion', 'comentarios_revision',
            'puntos_obtenidos', 'fecha_revision',
            'archivo_entrega'
        ]

        widgets = {
            'estado': forms.Select(),

            'fecha_inicio': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),

            'fecha_finalizacion': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            ),

            'fecha_revision': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'}
            )
        }

    def clean_titulo(self):
        titulo = self.cleaned_data['titulo']

        if len(titulo.strip()) < 3:
            raise forms.ValidationError(
                "El título debe tener al menos 3 caracteres."
            )

        return titulo.strip()

    def clean_descripcion(self):
        descripcion = self.cleaned_data['descripcion']

        if len(descripcion.strip()) < 10:
            raise forms.ValidationError(
                "La descripción debe tener al menos 10 caracteres."
            )

        return descripcion.strip()

    def clean_archivo_entrega(self):
        archivo = self.cleaned_data.get('archivo_entrega')

        if archivo:

            if archivo.size > 5 * 1024 * 1024:
                raise forms.ValidationError(
                    "El archivo no puede superar los 5 MB."
                )

            if not archivo.name.lower().endswith(
                ('.pdf', '.txt', '.srt', '.vtt')
            ):
                raise forms.ValidationError(
                    "Solo se permiten archivos PDF, TXT, SRT y VTT."
                )

        return archivo