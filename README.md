# AniAccess — Plataforma de Anime Accesible

**AniAccess** es una aplicación web desarrollada con **Django** cuyo objetivo es facilitar el acceso al anime a personas con distintas necesidades de accesibilidad (auditiva, visual o fotosensible), conectando información sobre catálogos, plataformas de streaming, valoraciones de la comunidad y un sistema de voluntariado colaborativo.

---

## Estructura del proyecto

```text
AniAccess/
├── AniAccess/
│   ├── fixtures/
│   │   └── datos_iniciales.json
│   ├── migrations/
│   ├── static/
│   │   └── AniAccess/
│   │       ├── css/
│   │       │   └── estilos.css
│   │       ├── js/
│   │       │   └── scripts.js
│   │       └── img/
│   │           └── logo.svg
│   ├── templates/
│   │   └── AniAccess/
│   │       ├── base.html
│   │       ├── navbar.html
│   │       ├── footer.html
│   │       ├── crud/ (plantillas de gestión)
│   │       ├── includes/
│   │       │   └── (plantillas parciales para los bucles)
│   │       ├── index.html
│   │       ├── catalogo_animes.html
│   │       ├── detalle_anime.html
│   │       ├── comparador_plataformas.html
│   │       ├── buscador_accesibilidad.html
│   │       ├── perfil_usuario.html
│   │       ├── animes_favoritos.html
│   │       ├── ranking_accesibilidad.html
│   │       ├── ranking_voluntarios.html
│   │       ├── detalle_colaboracion.html
│   │       ├── catalogo_insignias.html
│   │       ├── 400.html
│   │       ├── 403.html
│   │       ├── 404.html
│   │       └── 500.html
│   ├── forms.py
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── media/
│   ├── animes/
│   ├── plataformas/
│   └── insignias/
├── mysite/
│   ├── settings.py
│   └── urls.py
├── db.sqlite3
├── manage.py
└── README.md
```

---

## Modelos de datos (`AniAccess/models.py`)

El sistema se apoya en **12 modelos relacionales** registrados en `AniAccess/admin.py`:

1. **`Anime`**: Información general de cada obra (`titulo`, `titulo_original`, `sinopsis`, `anio_estreno`, `num_episodios`, `tipo`, `estado`, `imagen`).
2. **`Plataforma`**: Servicios de streaming (`Crunchyroll`, `Netflix`, `Prime Video`, etc.) con logotipo (`logo`).
3. **`Disponibilidad`**: Tabla intermedia (`through`) entre `Anime`, `Plataforma` e `Idioma` con atributos propios (`subtitulos`, `doblaje`, `fecha_inicio`, `fecha_fin`, `activo`).
4. **`Accesibilidad`**: Ficha `OneToOne` asociada a cada anime con sus opciones (`subtitulos_accesibles`, `audiodescripcion`, `descripcion_sonidos`, `lengua_signos`, `doblaje`, `contraste_visual`).
5. **`TipoDiscapacidad`**: Clasificación de necesidades (`Discapacidad Auditiva`, `Discapacidad Visual`, `Sensibilidad Fotosensible`).
6. **`Idioma`**: Catálogo de idiomas y códigos ISO (`es-ES`, `ja-JP`, `en-US`).
7. **`Usuario`**: Cuentas de usuario de la plataforma.
8. **`PerfilAccesibilidad`**: Preferencias individuales `OneToOne` de cada usuario.
9. **`Valoracion`**: Puntuaciones y reseñas de accesibilidad realizadas por los usuarios sobre los animes.
10. **`Voluntario`**: Perfil colaborador asociado `OneToOne` a un usuario, con puntos y especialidad.
11. **`Colaboracion`**: Trabajos de subtitulado, audiodescripción o revisión realizados por voluntarios.
12. **`Insignia`**: Logros y reconocimientos desbloqueables por los voluntarios con icono personalizado (`icono`).

---

## Mapa de URLs y Vistas

| Nº | Sección | Ruta URL | Nombre de ruta (`name`) | Vista (`views.py`) |
| :- | :--- | :--- | :--- | :--- |
| 0 | **Inicio** | `/` | `index` | `index` |
| 1 | **Catálogo de animes** | `/animes/` | `catalogo_animes` | `catalogo_animes` |
| 2 | **Detalle del anime** | `/animes/<int:id>/` | `detalle_anime` | `detalle_anime` |
| 3 | **Comparador de plataformas** | `/plataformas/` | `comparador_plataformas` | `comparador_plataformas` |
| 4 | **Buscador de accesibilidad** | `/accesibilidad/` | `buscador_accesibilidad` | `buscador_accesibilidad` |
| 5 | **Perfil de usuario** | `/usuarios/<str:nombre>/` | `perfil_usuario` | `perfil_usuario` |
| 6 | **Animes favoritos** | `/usuarios/<str:nombre>/favoritos/` | `animes_favoritos` | `animes_favoritos` |
| 7 | **Ranking de accesibilidad** | `/ranking-accesibilidad/` | `ranking_accesibilidad` | `ranking_accesibilidad` |
| 8 | **Ranking de voluntarios** | `/voluntariado/` | `ranking_voluntarios` | `ranking_voluntarios` |
| 9 | **Detalle de colaboración** | `/voluntariado/colaboraciones/<int:id>/<str:estado>/` | `detalle_colaboracion` | `detalle_colaboracion` |
| 10 | **Catálogo de insignias** | `/voluntariado/insignias/` | `catalogo_insignias` | `catalogo_insignias` |

### Páginas de error personalizadas (`mysite/urls.py`)

- **`400.html`** (`handler400` → `error_400`): Solicitud incorrecta.
- **`403.html`** (`handler403` → `error_403`): Acceso denegado.
- **`404.html`** (`handler404` → `error_404`): Página no encontrada.
- **`500.html`** (`handler500` → `error_500`): Error interno del servidor.

---

## Diseño y Recursos Multimedia (`static/` y `media/`)

- **Interfaz oscura accesible (`estilos.css`):** Diseñada con variables CSS personalizadas, rejillas adaptables (`CSS Grid`), tarjetas de presentación y tipografías `Space Grotesk` y `DM Sans`.
- **Gestión de imágenes (`MEDIA_URL` y `MEDIA_ROOT`):** Configurada en `mysite/settings.py` y servida en desarrollo desde `mysite/urls.py`. Incluye portadas de animes encuadradas sin recortes (`object-fit: contain`), logotipos de plataformas e iconos de insignias procesados con fondo transparente en formato `PNG`.

---

## Instalación y puesta en marcha

1. **Activar el entorno virtual:**
   ```bash
   python3 -m venv myvenv
   source myvenv/bin/activate
   pip install -r requirements.txt
   ```

2. **Aplicar las migraciones a la base de datos:**
   ```bash
   python3 manage.py migrate
   ```

3. **Cargar los datos iniciales de prueba (fixture), solo si la base está vacía:**
   ```bash
   python3 manage.py loaddata datos_iniciales.json
   ```

4. **Crear un administrador si no existe y arrancar el servidor:**
   ```bash
   python3 manage.py createsuperuser
   python3 manage.py check
   python3 manage.py runserver
   ```

5. **Acceder a la aplicación:**
   - Web pública: `http://127.0.0.1:8000/`
   - Panel de administración: `http://127.0.0.1:8000/admin/`

---

## Consultas ORM y SQL RAW

Todas las vistas implementan consultas optimizadas mediante el **ORM de Django** (`select_related`, `prefetch_related`, `annotate`, `Count`, `Avg`, objetos `Q` y `distinct`), acompañadas de su consulta equivalente en **SQL RAW** (`Model.objects.raw()`) documentada y comentada dentro de `AniAccess/views.py`.

---

## Templates de Django (actividad de plantillas)

### Estructura y herencia

- `base.html`: plantilla principal de la aplicación.
- `navbar.html`: menú de navegación superior.
- `footer.html`: pie de página.
- `base.html` incluye el menú y el pie mediante `include`.
- Todas las páginas heredan de `base.html` mediante `extends`.
- La plantilla base contiene los bloques `title`, `header` y `content`.
- Las plantillas de listas utilizan archivos parciales dentro de
  `templates/AniAccess/includes/` para separar el contenido de los bucles.

### Recursos estáticos

Los recursos se cargan mediante el sistema `static` de Django:

- CSS: `static/AniAccess/css/estilos.css`
- JavaScript: `static/AniAccess/js/scripts.js`
- Logotipo: `static/AniAccess/img/logo.svg`

El CSS y JavaScript se cargan desde `base.html`.
El logotipo se utiliza desde `navbar.html`.

### Template tags utilizados

| Template tag | Ubicación |
|---|---|
| extends | Todas las páginas |
| include | base.html y plantillas parciales de includes/ |
| block | base.html (title, header y content) |
| if | catalogo_animes.html, detalle_anime.html y perfil_usuario.html |
| else | catalogo_animes_bucle_4.html y detalle_anime.html |
| for | Catálogos, rankings, favoritos y perfiles |
| empty | Listas de animes, plataformas, insignias y rankings |
| url | navbar.html y enlaces internos |
| static | base.html y navbar.html |
| load | base.html y navbar.html |

### Operadores utilizados en los IF

Se utilizan los siguientes operadores:

| Operador | Ubicación |
|---|---|
| == | includes/catalogo_animes_bucle_4.html |
| != | includes/catalogo_animes_bucle_4.html |
| or | includes/catalogo_animes_bucle_4.html |
| and | includes/catalogo_animes_bucle_4.html |
| >= | includes/catalogo_animes_bucle_4.html |
| > | includes/catalogo_animes_bucle_4.html |

### Filtros utilizados

Se utilizan los siguientes filtros de Django:

| Filtro | Ubicación |
|---|---|
| date | detalle_colaboracion.html, perfil_usuario.html y otras plantillas |
| default | detalle_anime_bucle_11.html y detalle_colaboracion.html |
| yesno | perfil_usuario.html y otras plantillas |
| floatformat | detalle_anime.html y ranking_accesibilidad.html |
| truncatewords | catalogo_animes_bucle_4.html y otras plantillas |
| upper | includes/catalogo_animes_bucle_4.html |
| lower | perfil_usuario.html |
| capfirst | includes/catalogo_animes_bucle_4.html |
| title | includes/catalogo_animes_bucle_4.html |
| default_if_none | includes/catalogo_animes_bucle_4.html |
| length | catalogo_animes.html |
| pluralize | catalogo_animes.html |

### Formato de fechas

Las fechas se muestran utilizando el filtro `date`:

- `d/m/Y`: día, mes y año.
- `d/m/Y H:i`: día, mes, año y hora.

También se utilizan los filtros `default` para mostrar textos alternativos
cuando una fecha no está disponible.

---
## CRUD completo

La rama `CRUD` parte de `Templates`, igual que `CRUD_Crear`, `CRUD_Leer`, `CRUD_Actualizar` y `CRUD_Eliminar`. Integra las cuatro operaciones sin merges. Se mantienen los modelos, las consultas originales y las plantillas. Las vistas están en `views.py`, los 18 formularios en `forms.py` y las rutas en `urls.py`. La carpeta `templates/AniAccess/crud/` contiene exclusivamente HTML reutilizable.

Panel: http://127.0.0.1:8000/crud/ (requiere usuario activo con permiso staff).

| Modelo | Crear | Leer | Actualizar | Eliminar |
|---|---|---|---|---|
| Anime | `/crud/crear/anime/` | `/crud/leer/anime/` | `/crud/actualizar/anime/` | `/crud/eliminar/anime/` |
| Plataforma | `/crud/crear/plataforma/` | `/crud/leer/plataforma/` | `/crud/actualizar/plataforma/` | `/crud/eliminar/plataforma/` |
| Usuario | `/crud/crear/usuario/` | `/crud/leer/usuario/` | `/crud/actualizar/usuario/` | `/crud/eliminar/usuario/` |
| Valoracion | `/crud/crear/valoracion/` | `/crud/leer/valoracion/` | `/crud/actualizar/valoracion/` | `/crud/eliminar/valoracion/` |
| Insignia | `/crud/crear/insignia/` | `/crud/leer/insignia/` | `/crud/actualizar/insignia/` | `/crud/eliminar/insignia/` |
| Colaboracion | `/crud/crear/colaboracion/` | `/crud/leer/colaboracion/` | `/crud/actualizar/colaboracion/` | `/crud/eliminar/colaboracion/` |

Actualizar y eliminar utilizan además `<int:pk>/` para seleccionar un registro. Crear y actualizar usan ModelForm, POST, CSRF e instance para editar; leer usa GET y tres filtros combinables; eliminar exige POST tras confirmación y controla relaciones protegidas. Las relaciones CASCADE pueden borrar dependencias.

### Validaciones y widgets

| Modelo | Crear y actualizar | Leer: tres campos y validaciones | Widget destacado |
|---|---|---|---|
| Anime | Título ≥3, sinopsis ≥10 | Título y tipo ≥2, año 1900–2100 | Textarea |
| Plataforma | Nombre ≥2, descripción ≥10 | Nombre y web ≥2, activa mediante opciones | URLInput |
| Usuario | Nombre ≥3, fecha no futura | Nombre ≥2, email válido, fecha no futura | DateInput |
| Valoracion | Puntuación y audio 1–5 | Usuario y anime existentes, puntuación 1–5 | NumberInput |
| Insignia | Nombre ≥3, descripción ≥10 | Nombre ≥2, puntos ≥0, activa mediante opciones | CheckboxInput |
| Colaboracion | Título ≥3, descripción ≥10 | Título ≥2, tipo y estado mediante opciones | Select |

Los campos de búsqueda son opcionales. Los errores se muestran junto al campo. Las imágenes (portada, logo e icono) y archivos de colaboración se reciben con request.FILES y multipart/form-data; máximo 5 MB por archivo nuevo. Colaboración admite PDF, TXT, SRT y VTT. Si falla la validación se debe volver a seleccionar el archivo nuevo. Al editar sin subir otro archivo se conserva el existente, salvo que se marque limpiar. Borrar un registro no borra automáticamente el archivo físico.

### Diseño y pruebas

El panel muestra contadores, tarjetas, navegación entre operaciones, accesos a edición y borrado desde búsquedas y mensajes. Se reutilizan las variables originales de AniAccess y se mantiene el diseño adaptable.

Comprobar los seis modelos: crear un registro válido e inválido, buscar con tres filtros, editar sin duplicar, cancelar y confirmar borrado; comprobar archivos, acceso sin permisos y 404.

### Rúbrica

6 × (0,50 crear + 0,50 leer + 0,25 actualizar + 0,25 eliminar) = 9 puntos; subida y visualización multimedia = 1 punto adicional. Total máximo: 10 puntos, sujeto a las pruebas y evaluación.
