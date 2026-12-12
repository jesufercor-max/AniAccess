from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models.deletion import ProtectedError, RestrictedError
from .forms import (
    AnimeForm,
    PlataformaForm,
    UsuarioForm,
    ValoracionForm,
    InsigniaForm,
    ColaboracionForm,
    BuscarAnimeForm,
    BuscarPlataformaForm,
    BuscarUsuarioForm,
    BuscarValoracionForm,
    BuscarInsigniaForm,
    BuscarColaboracionForm,
    ActualizarAnimeForm,
    ActualizarPlataformaForm,
    ActualizarUsuarioForm,
    ActualizarValoracionForm,
    ActualizarInsigniaForm,
    ActualizarColaboracionForm,
)

from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Count, Avg
from .models import (
    Anime, Plataforma, Disponibilidad, Accesibilidad,
    TipoDiscapacidad, Idioma, Usuario, PerfilAccesibilidad,
    Valoracion, Voluntario, Colaboracion, Insignia
)


# Index
def index(request):
    return render(request, 'AniAccess/index.html')


# Vista 1: Catálogo de Animes
def catalogo_animes(request):
    buscar = request.GET.get('buscar', '')
    animes = Anime.objects.filter(
        Q(estado='En emisión') &
        (Q(titulo__icontains=buscar) | Q(titulo_original__icontains=buscar))
    ).order_by('-anio_estreno')[:20]

    # SQL RAW:
    # animes = Anime.objects.raw(
    #     "SELECT * FROM AniAccess_anime WHERE estado = %s AND (titulo LIKE %s OR titulo_original LIKE %s) ORDER BY anio_estreno DESC LIMIT 20",
    #     ['En emisión', f'%{buscar}%', f'%{buscar}%']
    # )

    return render(request, 'AniAccess/catalogo_animes.html', {
        'animes': animes,
        'buscar': buscar
    })


# Vista 2: Detalle del Anime
def detalle_anime(request, id):
    anime = get_object_or_404(
        Anime.objects
        .select_related('accesibilidad')
        .prefetch_related(
            'plataformas',
            'disponibilidades__idioma',
            'disponibilidades__plataforma',
            'valoraciones__usuario',
            'accesibilidad__tipos_discapacidad'
        )
        .annotate(
            total_valoraciones=Count('valoraciones', distinct=True),
            media_valoraciones=Avg('valoraciones__accesibilidad_general')
        ),
        id=id
    )

    # SQL RAW:
    # anime = Anime.objects.raw(
    #     "SELECT a.*, COUNT(DISTINCT v.id) AS total_valoraciones, AVG(v.accesibilidad_general) AS media_valoraciones "
    #     "FROM AniAccess_anime a LEFT JOIN AniAccess_valoracion v ON v.anime_id = a.id WHERE a.id = %s GROUP BY a.id",
    #     [id]
    # )

    return render(request, 'AniAccess/detalle_anime.html', {'anime': anime})


# Vista 3: Comparador de Plataformas
def comparador_plataformas(request):
    plataformas = Plataforma.objects.filter(
        activa=True
    ).prefetch_related(
        'disponibilidades__anime',
        'disponibilidades__idioma'
    ).annotate(
        total_animes=Count('animes', distinct=True)
    ).order_by('nombre')

    return render(request, 'AniAccess/comparador_plataformas.html', {'plataformas': plataformas})


# Vista 4: Buscador de Accesibilidad
def buscador_accesibilidad(request):
    animes = Anime.objects.filter(
        Q(accesibilidad__subtitulos_accesibles=True) |
        Q(accesibilidad__audiodescripcion=True) |
        Q(accesibilidad__lengua_signos=True)
    ).select_related(
        'accesibilidad'
    ).prefetch_related(
        'accesibilidad__tipos_discapacidad'
    ).distinct().order_by('titulo')

    # SQL RAW:
    # animes = Anime.objects.raw(
    #     "SELECT DISTINCT a.* FROM AniAccess_anime a INNER JOIN AniAccess_accesibilidad ac ON ac.anime_id = a.id "
    #     "WHERE ac.subtitulos_accesibles = 1 OR ac.audiodescripcion = 1 OR ac.lengua_signos = 1 ORDER BY a.titulo"
    # )

    return render(request, 'AniAccess/buscador_accesibilidad.html', {'animes': animes})


# Vista 5: Perfil de Usuario
def perfil_usuario(request, nombre):
    usuario = get_object_or_404(
        Usuario.objects
        .select_related('perfil_accesibilidad', 'voluntario')
        .prefetch_related(
            'perfil_accesibilidad__tipos_discapacidad',
            'valoraciones__anime',
            'voluntario__insignias',
            'voluntario__colaboraciones'
        ),
        nombre_usuario=nombre
    )
    return render(request, 'AniAccess/perfil_usuario.html', {'usuario': usuario})


# Vista 6: Animes Favoritos del Usuario
def animes_favoritos(request, nombre):
    usuario = get_object_or_404(Usuario, nombre_usuario=nombre)
    buscar = request.GET.get('buscar', '')

    animes = Anime.objects.filter(
        Q(usuarios_favoritos=usuario) &
        (Q(titulo__icontains=buscar) | Q(titulo_original__icontains=buscar))
    ).prefetch_related(
        'plataformas',
        'disponibilidades__idioma'
    ).order_by('titulo')

    # SQL RAW:
    # animes = Anime.objects.raw(
    #     "SELECT a.* FROM AniAccess_anime a INNER JOIN AniAccess_anime_usuarios_favoritos f ON f.anime_id = a.id "
    #     "WHERE f.usuario_id = %s AND (a.titulo LIKE %s OR a.titulo_original LIKE %s) ORDER BY a.titulo",
    #     [usuario.id, f'%{buscar}%', f'%{buscar}%']
    # )

    return render(request, 'AniAccess/animes_favoritos.html', {
        'usuario': usuario,
        'animes': animes,
        'buscar': buscar
    })


# Vista 7: Ranking de Accesibilidad
def ranking_accesibilidad(request):
    animes = Anime.objects.annotate(
        total_valoraciones=Count('valoraciones', distinct=True),
        media_puntuacion=Avg('valoraciones__accesibilidad_general')
    ).filter(
        total_valoraciones__gte=1,
        media_puntuacion__gte=3
    ).order_by('-media_puntuacion', '-total_valoraciones')[:10]

    # SQL RAW:
    # animes = Anime.objects.raw(
    #     "SELECT a.*, COUNT(DISTINCT v.id) AS total_valoraciones, AVG(v.accesibilidad_general) AS media_puntuacion "
    #     "FROM AniAccess_anime a INNER JOIN AniAccess_valoracion v ON v.anime_id = a.id "
    #     "GROUP BY a.id HAVING COUNT(DISTINCT v.id) >= 1 AND AVG(v.accesibilidad_general) >= 3 "
    #     "ORDER BY media_puntuacion DESC, total_valoraciones DESC LIMIT 10"
    # )

    return render(request, 'AniAccess/ranking_accesibilidad.html', {'animes': animes})


# Vista 8: Ranking de Voluntarios
def ranking_voluntarios(request):
    voluntarios = Voluntario.objects.filter(
        disponible=True
    ).select_related('usuario').prefetch_related(
        'insignias', 'colaboraciones'
    ).annotate(
        total_colaboraciones=Count(
            'colaboraciones',
            filter=Q(colaboraciones__estado='Aprobada'),
            distinct=True
        )
    ).order_by('-puntos', '-total_colaboraciones')[:10]

    # SQL RAW:
    # voluntarios = Voluntario.objects.raw(
    #     "SELECT v.*, COUNT(DISTINCT CASE WHEN c.estado = 'Aprobada' THEN c.id END) AS total_colaboraciones "
    #     "FROM AniAccess_voluntario v INNER JOIN AniAccess_usuario u ON u.id = v.usuario_id "
    #     "LEFT JOIN AniAccess_colaboracion c ON c.voluntario_id = v.id WHERE v.disponible = 1 "
    #     "GROUP BY v.id ORDER BY v.puntos DESC, total_colaboraciones DESC LIMIT 10"
    # )

    return render(request, 'AniAccess/ranking_voluntarios.html', {'voluntarios': voluntarios})


# Vista 9: Detalle de Colaboración
def detalle_colaboracion(request, id, estado):
    colaboracion = get_object_or_404(
        Colaboracion.objects.select_related('voluntario__usuario'),
        id=id,
        estado=estado
    )

    # SQL RAW:
    # colaboracion = Colaboracion.objects.raw(
    #     "SELECT c.* FROM AniAccess_colaboracion c INNER JOIN AniAccess_voluntario v ON v.id = c.voluntario_id "
    #     "INNER JOIN AniAccess_usuario u ON u.id = v.usuario_id WHERE c.id = %s AND c.estado = %s",
    #     [id, estado]
    # )

    return render(request, 'AniAccess/detalle_colaboracion.html', {'colaboracion': colaboracion})


# Vista 10: Catálogo de Insignias
def catalogo_insignias(request):
    insignias = Insignia.objects.filter(
        activa=True
    ).annotate(
        total_voluntarios=Count('voluntarios', distinct=True)
    ).prefetch_related('voluntarios__usuario').order_by('puntos_necesarios')

    # SQL RAW:
    # insignias = Insignia.objects.raw(
    #     "SELECT i.*, COUNT(DISTINCT vi.voluntario_id) AS total_voluntarios FROM AniAccess_insignia i "
    #     "LEFT JOIN AniAccess_voluntario_insignias vi ON vi.insignia_id = i.id WHERE i.activa = 1 "
    #     "GROUP BY i.id ORDER BY i.puntos_necesarios"
    # )

    return render(request, 'AniAccess/catalogo_insignias.html', {'insignias': insignias})


# Manejadores de Error HTTP
def error_400(request, exception):
    return render(request, 'AniAccess/400.html', status=400)


def error_403(request, exception):
    return render(request, 'AniAccess/403.html', status=403)


def error_404(request, exception):
    return render(request, 'AniAccess/404.html', status=404)


def error_500(request):
    return render(request, 'AniAccess/500.html', status=500)


# Panel CRUD
@staff_member_required
def menu_crud(request, operacion=None):
    modelos = []
    for modelo in [Anime, Plataforma, Usuario, Valoracion, Insignia, Colaboracion]:
        nombre = modelo.__name__.lower()
        plural = {'valoracion': 'valoraciones', 'colaboracion': 'colaboraciones'}.get(nombre, nombre+'s')
        modelos.append({'nombre': modelo.__name__, 'total': modelo.objects.count(), 'crear': 'crear_'+nombre, 'leer': 'buscar_'+plural, 'actualizar': 'listado_actualizar_'+plural, 'eliminar': 'listado_eliminar_'+plural})
    return render(request, 'AniAccess/crud/inicio.html', {'modelos': modelos, 'operacion': operacion})



# CRUD - CREAR


@staff_member_required
def crear_anime(request):
    mensaje = ""
    if request.method == "POST":
        form = AnimeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("crear_anime")
    else:
        form = AnimeForm()
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Crear Anime", "mensaje": mensaje, "volver": "buscar_animes"})


@staff_member_required
def crear_plataforma(request):
    mensaje = ""
    if request.method == "POST":
        form = PlataformaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("crear_plataforma")
    else:
        form = PlataformaForm()
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Crear Plataforma", "mensaje": mensaje, "volver": "buscar_plataformas"})


@staff_member_required
def crear_usuario(request):
    mensaje = ""
    if request.method == "POST":
        form = UsuarioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("crear_usuario")
    else:
        form = UsuarioForm()
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Crear Usuario", "mensaje": mensaje, "volver": "buscar_usuarios"})


@staff_member_required
def crear_valoracion(request):
    mensaje = ""
    if request.method == "POST":
        form = ValoracionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("crear_valoracion")
    else:
        form = ValoracionForm()
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Crear Valoracion", "mensaje": mensaje, "volver": "buscar_valoraciones"})


@staff_member_required
def crear_insignia(request):
    mensaje = ""
    if request.method == "POST":
        form = InsigniaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("crear_insignia")
    else:
        form = InsigniaForm()
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Crear Insignia", "mensaje": mensaje, "volver": "buscar_insignias"})


@staff_member_required
def crear_colaboracion(request):
    mensaje = ""
    if request.method == "POST":
        form = ColaboracionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("crear_colaboracion")
    else:
        form = ColaboracionForm()
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Crear Colaboracion", "mensaje": mensaje, "volver": "buscar_colaboraciones"})




# CRUD - LEER


@staff_member_required
def buscar_animes(request):
    form = BuscarAnimeForm(request.GET or None)
    objetos = Anime.objects.order_by("pk")
    if form.is_valid():
        titulo = form.cleaned_data["titulo"]
        if titulo is not None and titulo != "":
            objetos = objetos.filter(titulo__icontains=titulo)
        tipo = form.cleaned_data["tipo"]
        if tipo is not None and tipo != "":
            objetos = objetos.filter(tipo__icontains=tipo)
        anio_estreno = form.cleaned_data["anio_estreno"]
        if anio_estreno is not None and anio_estreno != "":
            objetos = objetos.filter(anio_estreno=anio_estreno)
    elif request.GET:
        objetos = objetos.none()
    return render(request, "AniAccess/crud/lista.html", {"form": form, "objetos": objetos, "editar": "actualizar_anime", "borrar": "eliminar_anime", "crear": "crear_anime", "titulo": "Buscar Anime"})


@staff_member_required
def buscar_plataformas(request):
    form = BuscarPlataformaForm(request.GET or None)
    objetos = Plataforma.objects.order_by("pk")
    if form.is_valid():
        nombre = form.cleaned_data["nombre"]
        if nombre is not None and nombre != "":
            objetos = objetos.filter(nombre__icontains=nombre)
        web = form.cleaned_data["web"]
        if web is not None and web != "":
            objetos = objetos.filter(web__icontains=web)
        activa = form.cleaned_data["activa"]
        if activa is not None and activa != "":
            objetos = objetos.filter(activa=(activa == "1"))
    elif request.GET:
        objetos = objetos.none()
    return render(request, "AniAccess/crud/lista.html", {"form": form, "objetos": objetos, "editar": "actualizar_plataforma", "borrar": "eliminar_plataforma", "crear": "crear_plataforma", "titulo": "Buscar Plataforma"})


@staff_member_required
def buscar_usuarios(request):
    form = BuscarUsuarioForm(request.GET or None)
    objetos = Usuario.objects.order_by("pk")
    if form.is_valid():
        nombre_usuario = form.cleaned_data["nombre_usuario"]
        if nombre_usuario is not None and nombre_usuario != "":
            objetos = objetos.filter(nombre_usuario__icontains=nombre_usuario)
        email = form.cleaned_data["email"]
        if email is not None and email != "":
            objetos = objetos.filter(email__icontains=email)
        fecha_nacimiento = form.cleaned_data["fecha_nacimiento"]
        if fecha_nacimiento is not None and fecha_nacimiento != "":
            objetos = objetos.filter(fecha_nacimiento=fecha_nacimiento)
    elif request.GET:
        objetos = objetos.none()
    return render(request, "AniAccess/crud/lista.html", {"form": form, "objetos": objetos, "editar": "actualizar_usuario", "borrar": "eliminar_usuario", "crear": "crear_usuario", "titulo": "Buscar Usuario"})


@staff_member_required
def buscar_valoraciones(request):
    form = BuscarValoracionForm(request.GET or None)
    objetos = Valoracion.objects.order_by("pk")
    if form.is_valid():
        usuario = form.cleaned_data["usuario"]
        if usuario is not None and usuario != "":
            objetos = objetos.filter(usuario=usuario)
        anime = form.cleaned_data["anime"]
        if anime is not None and anime != "":
            objetos = objetos.filter(anime=anime)
        puntuacion = form.cleaned_data["puntuacion"]
        if puntuacion is not None and puntuacion != "":
            objetos = objetos.filter(puntuacion=puntuacion)
    elif request.GET:
        objetos = objetos.none()
    return render(request, "AniAccess/crud/lista.html", {"form": form, "objetos": objetos, "editar": "actualizar_valoracion", "borrar": "eliminar_valoracion", "crear": "crear_valoracion", "titulo": "Buscar Valoracion"})


@staff_member_required
def buscar_insignias(request):
    form = BuscarInsigniaForm(request.GET or None)
    objetos = Insignia.objects.order_by("pk")
    if form.is_valid():
        nombre = form.cleaned_data["nombre"]
        if nombre is not None and nombre != "":
            objetos = objetos.filter(nombre__icontains=nombre)
        puntos_necesarios = form.cleaned_data["puntos_necesarios"]
        if puntos_necesarios is not None and puntos_necesarios != "":
            objetos = objetos.filter(puntos_necesarios=puntos_necesarios)
        activa = form.cleaned_data["activa"]
        if activa is not None and activa != "":
            objetos = objetos.filter(activa=(activa == "1"))
    elif request.GET:
        objetos = objetos.none()
    return render(request, "AniAccess/crud/lista.html", {"form": form, "objetos": objetos, "editar": "actualizar_insignia", "borrar": "eliminar_insignia", "crear": "crear_insignia", "titulo": "Buscar Insignia"})


@staff_member_required
def buscar_colaboraciones(request):
    form = BuscarColaboracionForm(request.GET or None)
    objetos = Colaboracion.objects.order_by("pk")
    if form.is_valid():
        titulo = form.cleaned_data["titulo"]
        if titulo is not None and titulo != "":
            objetos = objetos.filter(titulo__icontains=titulo)
        tipo = form.cleaned_data["tipo"]
        if tipo is not None and tipo != "":
            objetos = objetos.filter(tipo__icontains=tipo)
        estado = form.cleaned_data["estado"]
        if estado is not None and estado != "":
            objetos = objetos.filter(estado__icontains=estado)
    elif request.GET:
        objetos = objetos.none()
    return render(request, "AniAccess/crud/lista.html", {"form": form, "objetos": objetos, "editar": "actualizar_colaboracion", "borrar": "eliminar_colaboracion", "crear": "crear_colaboracion", "titulo": "Buscar Colaboracion"})




# CRUD - ACTUALIZAR


@staff_member_required
def listado_actualizar_animes(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Actualizar Anime", "objetos": Anime.objects.order_by("pk"), "accion": "actualizar_anime", "etiqueta": "Editar"})


@staff_member_required
def actualizar_anime(request, pk):
    objeto = get_object_or_404(Anime, pk=pk)
    mensaje = ""
    if request.method == "POST":
        form = ActualizarAnimeForm(request.POST, request.FILES, instance=objeto)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("listado_actualizar_animes")
    else:
        form = ActualizarAnimeForm(instance=objeto)
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Actualizar Anime", "mensaje": mensaje, "volver": "buscar_animes", "objeto": objeto})


@staff_member_required
def listado_actualizar_plataformas(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Actualizar Plataforma", "objetos": Plataforma.objects.order_by("pk"), "accion": "actualizar_plataforma", "etiqueta": "Editar"})


@staff_member_required
def actualizar_plataforma(request, pk):
    objeto = get_object_or_404(Plataforma, pk=pk)
    mensaje = ""
    if request.method == "POST":
        form = ActualizarPlataformaForm(request.POST, request.FILES, instance=objeto)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("listado_actualizar_plataformas")
    else:
        form = ActualizarPlataformaForm(instance=objeto)
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Actualizar Plataforma", "mensaje": mensaje, "volver": "buscar_plataformas", "objeto": objeto})


@staff_member_required
def listado_actualizar_usuarios(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Actualizar Usuario", "objetos": Usuario.objects.order_by("pk"), "accion": "actualizar_usuario", "etiqueta": "Editar"})


@staff_member_required
def actualizar_usuario(request, pk):
    objeto = get_object_or_404(Usuario, pk=pk)
    mensaje = ""
    if request.method == "POST":
        form = ActualizarUsuarioForm(request.POST, request.FILES, instance=objeto)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("listado_actualizar_usuarios")
    else:
        form = ActualizarUsuarioForm(instance=objeto)
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Actualizar Usuario", "mensaje": mensaje, "volver": "buscar_usuarios", "objeto": objeto})


@staff_member_required
def listado_actualizar_valoraciones(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Actualizar Valoracion", "objetos": Valoracion.objects.order_by("pk"), "accion": "actualizar_valoracion", "etiqueta": "Editar"})


@staff_member_required
def actualizar_valoracion(request, pk):
    objeto = get_object_or_404(Valoracion, pk=pk)
    mensaje = ""
    if request.method == "POST":
        form = ActualizarValoracionForm(request.POST, request.FILES, instance=objeto)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("listado_actualizar_valoraciones")
    else:
        form = ActualizarValoracionForm(instance=objeto)
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Actualizar Valoracion", "mensaje": mensaje, "volver": "buscar_valoraciones", "objeto": objeto})


@staff_member_required
def listado_actualizar_insignias(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Actualizar Insignia", "objetos": Insignia.objects.order_by("pk"), "accion": "actualizar_insignia", "etiqueta": "Editar"})


@staff_member_required
def actualizar_insignia(request, pk):
    objeto = get_object_or_404(Insignia, pk=pk)
    mensaje = ""
    if request.method == "POST":
        form = ActualizarInsigniaForm(request.POST, request.FILES, instance=objeto)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("listado_actualizar_insignias")
    else:
        form = ActualizarInsigniaForm(instance=objeto)
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Actualizar Insignia", "mensaje": mensaje, "volver": "buscar_insignias", "objeto": objeto})


@staff_member_required
def listado_actualizar_colaboraciones(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Actualizar Colaboracion", "objetos": Colaboracion.objects.order_by("pk"), "accion": "actualizar_colaboracion", "etiqueta": "Editar"})


@staff_member_required
def actualizar_colaboracion(request, pk):
    objeto = get_object_or_404(Colaboracion, pk=pk)
    mensaje = ""
    if request.method == "POST":
        form = ActualizarColaboracionForm(request.POST, request.FILES, instance=objeto)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro guardado correctamente.")
            return redirect("listado_actualizar_colaboraciones")
    else:
        form = ActualizarColaboracionForm(instance=objeto)
    return render(request, "AniAccess/crud/form.html", {"form": form, "titulo": "Actualizar Colaboracion", "mensaje": mensaje, "volver": "buscar_colaboraciones", "objeto": objeto})




# CRUD - ELIMINAR


@staff_member_required
def listado_eliminar_animes(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Eliminar Anime", "objetos": Anime.objects.order_by("pk"), "accion": "eliminar_anime", "etiqueta": "Eliminar"})


@staff_member_required
def eliminar_anime(request, pk):
    objeto = get_object_or_404(Anime, pk=pk)
    if request.method == "POST":
        try:
            objeto.delete()
        except (ProtectedError, RestrictedError):
            messages.error(request, "No se puede eliminar: existen registros relacionados.")
            return redirect(request.path)
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("listado_eliminar_animes")
    return render(request, "AniAccess/crud/eliminar.html", {"objeto": objeto, "volver": "listado_eliminar_animes"})


@staff_member_required
def listado_eliminar_plataformas(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Eliminar Plataforma", "objetos": Plataforma.objects.order_by("pk"), "accion": "eliminar_plataforma", "etiqueta": "Eliminar"})


@staff_member_required
def eliminar_plataforma(request, pk):
    objeto = get_object_or_404(Plataforma, pk=pk)
    if request.method == "POST":
        try:
            objeto.delete()
        except (ProtectedError, RestrictedError):
            messages.error(request, "No se puede eliminar: existen registros relacionados.")
            return redirect(request.path)
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("listado_eliminar_plataformas")
    return render(request, "AniAccess/crud/eliminar.html", {"objeto": objeto, "volver": "listado_eliminar_plataformas"})


@staff_member_required
def listado_eliminar_usuarios(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Eliminar Usuario", "objetos": Usuario.objects.order_by("pk"), "accion": "eliminar_usuario", "etiqueta": "Eliminar"})


@staff_member_required
def eliminar_usuario(request, pk):
    objeto = get_object_or_404(Usuario, pk=pk)
    if request.method == "POST":
        try:
            objeto.delete()
        except (ProtectedError, RestrictedError):
            messages.error(request, "No se puede eliminar: existen registros relacionados.")
            return redirect(request.path)
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("listado_eliminar_usuarios")
    return render(request, "AniAccess/crud/eliminar.html", {"objeto": objeto, "volver": "listado_eliminar_usuarios"})


@staff_member_required
def listado_eliminar_valoraciones(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Eliminar Valoracion", "objetos": Valoracion.objects.order_by("pk"), "accion": "eliminar_valoracion", "etiqueta": "Eliminar"})


@staff_member_required
def eliminar_valoracion(request, pk):
    objeto = get_object_or_404(Valoracion, pk=pk)
    if request.method == "POST":
        try:
            objeto.delete()
        except (ProtectedError, RestrictedError):
            messages.error(request, "No se puede eliminar: existen registros relacionados.")
            return redirect(request.path)
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("listado_eliminar_valoraciones")
    return render(request, "AniAccess/crud/eliminar.html", {"objeto": objeto, "volver": "listado_eliminar_valoraciones"})


@staff_member_required
def listado_eliminar_insignias(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Eliminar Insignia", "objetos": Insignia.objects.order_by("pk"), "accion": "eliminar_insignia", "etiqueta": "Eliminar"})


@staff_member_required
def eliminar_insignia(request, pk):
    objeto = get_object_or_404(Insignia, pk=pk)
    if request.method == "POST":
        try:
            objeto.delete()
        except (ProtectedError, RestrictedError):
            messages.error(request, "No se puede eliminar: existen registros relacionados.")
            return redirect(request.path)
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("listado_eliminar_insignias")
    return render(request, "AniAccess/crud/eliminar.html", {"objeto": objeto, "volver": "listado_eliminar_insignias"})


@staff_member_required
def listado_eliminar_colaboraciones(request):
    return render(request, "AniAccess/crud/lista.html", {"titulo": "Eliminar Colaboracion", "objetos": Colaboracion.objects.order_by("pk"), "accion": "eliminar_colaboracion", "etiqueta": "Eliminar"})


@staff_member_required
def eliminar_colaboracion(request, pk):
    objeto = get_object_or_404(Colaboracion, pk=pk)
    if request.method == "POST":
        try:
            objeto.delete()
        except (ProtectedError, RestrictedError):
            messages.error(request, "No se puede eliminar: existen registros relacionados.")
            return redirect(request.path)
        messages.success(request, "Registro eliminado correctamente.")
        return redirect("listado_eliminar_colaboraciones")
    return render(request, "AniAccess/crud/eliminar.html", {"objeto": objeto, "volver": "listado_eliminar_colaboraciones"})
