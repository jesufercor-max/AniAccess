from django import forms
from .models import Anime, Plataforma, Usuario, Valoracion, Insignia, Colaboracion


# CREAR

class AnimeForm(forms.ModelForm):
    class Meta:
        model = Anime
        fields = ['titulo', 'titulo_original', 'sinopsis', 'anio_estreno', 'num_episodios', 'tipo', 'estado', 'imagen', 'usuarios_favoritos']
        widgets = {'sinopsis': forms.Textarea()}

    def clean_titulo(self):
        valor = self.cleaned_data["titulo"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_sinopsis(self):
        valor = self.cleaned_data["sinopsis"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_imagen(self):
        archivo = self.cleaned_data.get("imagen")
        if self.files.get("imagen") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        return archivo

class PlataformaForm(forms.ModelForm):
    class Meta:
        model = Plataforma
        fields = ['nombre', 'descripcion', 'web', 'logo', 'activa']
        widgets = {'web': forms.URLInput()}

    def clean_nombre(self):
        valor = self.cleaned_data["nombre"]
        if len(valor.strip()) < 2:
            raise forms.ValidationError("Debe tener al menos 2 caracteres.")
        return valor.strip()

    def clean_descripcion(self):
        valor = self.cleaned_data["descripcion"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_logo(self):
        archivo = self.cleaned_data.get("logo")
        if self.files.get("logo") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        return archivo

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre_usuario', 'email', 'fecha_nacimiento', 'activo']
        widgets = {'fecha_nacimiento': forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def clean_nombre_usuario(self):
        valor = self.cleaned_data["nombre_usuario"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_fecha_nacimiento(self):
        from datetime import date
        fecha = self.cleaned_data["fecha_nacimiento"]
        if fecha and fecha > date.today():
            raise forms.ValidationError("La fecha no puede ser futura.")
        return fecha

class ValoracionForm(forms.ModelForm):
    class Meta:
        model = Valoracion
        fields = ['usuario', 'anime', 'puntuacion', 'comentario', 'subtitulos_valoracion', 'audio_valoracion', 'accesibilidad_general', 'precision_accesibilidad', 'visible']
        widgets = {'puntuacion': forms.NumberInput()}

    def clean_puntuacion(self):
        valor = self.cleaned_data['puntuacion']
        if not 1 <= valor <= 5:
            raise forms.ValidationError('Debe estar entre 1 y 5.')
        return valor

    def clean_audio_valoracion(self):
        valor = self.cleaned_data['audio_valoracion']
        if not 1 <= valor <= 5:
            raise forms.ValidationError('Debe estar entre 1 y 5.')
        return valor

class InsigniaForm(forms.ModelForm):
    class Meta:
        model = Insignia
        fields = ['nombre', 'descripcion', 'icono', 'puntos_necesarios', 'colaboraciones_necesarias', 'activa']
        widgets = {'activa': forms.CheckboxInput()}

    def clean_nombre(self):
        valor = self.cleaned_data["nombre"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_descripcion(self):
        valor = self.cleaned_data["descripcion"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_icono(self):
        archivo = self.cleaned_data.get("icono")
        if self.files.get("icono") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        return archivo

class ColaboracionForm(forms.ModelForm):
    class Meta:
        model = Colaboracion
        fields = ['voluntario', 'titulo', 'descripcion', 'tipo', 'estado', 'fecha_inicio', 'fecha_finalizacion', 'comentarios_revision', 'puntos_obtenidos', 'fecha_revision', 'archivo_entrega']
        widgets = {'estado': forms.Select(), **{campo: forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M') for campo in ('fecha_inicio', 'fecha_finalizacion', 'fecha_revision')}}

    def clean_titulo(self):
        valor = self.cleaned_data["titulo"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_descripcion(self):
        valor = self.cleaned_data["descripcion"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_archivo_entrega(self):
        archivo = self.cleaned_data.get("archivo_entrega")
        if self.files.get("archivo_entrega") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        if self.files.get("archivo_entrega") and archivo and not archivo.name.lower().endswith((".pdf", ".txt", ".srt", ".vtt")):
            raise forms.ValidationError("Formato permitido: PDF, TXT, SRT o VTT.")
        return archivo


# LEER

class BuscarAnimeForm(forms.Form):
    titulo = forms.CharField(required=False, min_length=2, max_length=150)
    tipo = forms.CharField(required=False, min_length=2, max_length=150)
    anio_estreno = forms.IntegerField(required=False, min_value=1900, max_value=2100)

class BuscarPlataformaForm(forms.Form):
    nombre = forms.CharField(required=False, min_length=2, max_length=150)
    web = forms.CharField(required=False, min_length=2, max_length=150)
    activa = forms.ChoiceField(required=False, choices=[("", "Todos"), ("1", "Sí"), ("0", "No")])

class BuscarUsuarioForm(forms.Form):
    nombre_usuario = forms.CharField(required=False, min_length=2, max_length=150)
    email = forms.EmailField(required=False, max_length=150)
    fecha_nacimiento = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))

    def clean_fecha_nacimiento(self):
        from datetime import date
        fecha = self.cleaned_data["fecha_nacimiento"]
        if fecha and fecha > date.today():
            raise forms.ValidationError("La fecha no puede ser futura.")
        return fecha

class BuscarValoracionForm(forms.Form):
    usuario = forms.ModelChoiceField(queryset=Usuario.objects.order_by("pk"), required=False)
    anime = forms.ModelChoiceField(queryset=Anime.objects.order_by("pk"), required=False)
    puntuacion = forms.IntegerField(required=False, min_value=1, max_value=5)

class BuscarInsigniaForm(forms.Form):
    nombre = forms.CharField(required=False, min_length=2, max_length=150)
    puntos_necesarios = forms.IntegerField(required=False, min_value=0)
    activa = forms.ChoiceField(required=False, choices=[("", "Todos"), ("1", "Sí"), ("0", "No")])

class BuscarColaboracionForm(forms.Form):
    titulo = forms.CharField(required=False, min_length=2, max_length=150)
    tipo = forms.CharField(required=False, min_length=2, max_length=150)
    estado = forms.CharField(required=False, min_length=2, max_length=150)


# ACTUALIZAR

class ActualizarAnimeForm(forms.ModelForm):
    class Meta:
        model = Anime
        fields = ['titulo', 'titulo_original', 'sinopsis', 'anio_estreno', 'num_episodios', 'tipo', 'estado', 'imagen', 'usuarios_favoritos']
        widgets = {'sinopsis': forms.Textarea()}

    def clean_titulo(self):
        valor = self.cleaned_data["titulo"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_sinopsis(self):
        valor = self.cleaned_data["sinopsis"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_imagen(self):
        archivo = self.cleaned_data.get("imagen")
        if self.files.get("imagen") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        return archivo

class ActualizarPlataformaForm(forms.ModelForm):
    class Meta:
        model = Plataforma
        fields = ['nombre', 'descripcion', 'web', 'logo', 'activa']
        widgets = {'web': forms.URLInput()}

    def clean_nombre(self):
        valor = self.cleaned_data["nombre"]
        if len(valor.strip()) < 2:
            raise forms.ValidationError("Debe tener al menos 2 caracteres.")
        return valor.strip()

    def clean_descripcion(self):
        valor = self.cleaned_data["descripcion"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_logo(self):
        archivo = self.cleaned_data.get("logo")
        if self.files.get("logo") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        return archivo

class ActualizarUsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre_usuario', 'email', 'fecha_nacimiento', 'activo']
        widgets = {'fecha_nacimiento': forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")}

    def clean_nombre_usuario(self):
        valor = self.cleaned_data["nombre_usuario"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_fecha_nacimiento(self):
        from datetime import date
        fecha = self.cleaned_data["fecha_nacimiento"]
        if fecha and fecha > date.today():
            raise forms.ValidationError("La fecha no puede ser futura.")
        return fecha

class ActualizarValoracionForm(forms.ModelForm):
    class Meta:
        model = Valoracion
        fields = ['usuario', 'anime', 'puntuacion', 'comentario', 'subtitulos_valoracion', 'audio_valoracion', 'accesibilidad_general', 'precision_accesibilidad', 'visible']
        widgets = {'puntuacion': forms.NumberInput()}

    def clean_puntuacion(self):
        valor = self.cleaned_data['puntuacion']
        if not 1 <= valor <= 5:
            raise forms.ValidationError('Debe estar entre 1 y 5.')
        return valor

    def clean_audio_valoracion(self):
        valor = self.cleaned_data['audio_valoracion']
        if not 1 <= valor <= 5:
            raise forms.ValidationError('Debe estar entre 1 y 5.')
        return valor

class ActualizarInsigniaForm(forms.ModelForm):
    class Meta:
        model = Insignia
        fields = ['nombre', 'descripcion', 'icono', 'puntos_necesarios', 'colaboraciones_necesarias', 'activa']
        widgets = {'activa': forms.CheckboxInput()}

    def clean_nombre(self):
        valor = self.cleaned_data["nombre"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_descripcion(self):
        valor = self.cleaned_data["descripcion"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_icono(self):
        archivo = self.cleaned_data.get("icono")
        if self.files.get("icono") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        return archivo

class ActualizarColaboracionForm(forms.ModelForm):
    class Meta:
        model = Colaboracion
        fields = ['voluntario', 'titulo', 'descripcion', 'tipo', 'estado', 'fecha_inicio', 'fecha_finalizacion', 'comentarios_revision', 'puntos_obtenidos', 'fecha_revision', 'archivo_entrega']
        widgets = {'estado': forms.Select(), **{campo: forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M') for campo in ('fecha_inicio', 'fecha_finalizacion', 'fecha_revision')}}

    def clean_titulo(self):
        valor = self.cleaned_data["titulo"]
        if len(valor.strip()) < 3:
            raise forms.ValidationError("Debe tener al menos 3 caracteres.")
        return valor.strip()

    def clean_descripcion(self):
        valor = self.cleaned_data["descripcion"]
        if len(valor.strip()) < 10:
            raise forms.ValidationError("Debe tener al menos 10 caracteres.")
        return valor.strip()

    def clean_archivo_entrega(self):
        archivo = self.cleaned_data.get("archivo_entrega")
        if self.files.get("archivo_entrega") and archivo and archivo.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Máximo 5 MB.")
        if self.files.get("archivo_entrega") and archivo and not archivo.name.lower().endswith((".pdf", ".txt", ".srt", ".vtt")):
            raise forms.ValidationError("Formato permitido: PDF, TXT, SRT o VTT.")
        return archivo


# ELIMINAR
