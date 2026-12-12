# AniAccess – CRUD Crear

## Autor

Jesús Fernández  
Álvaro Lorenzo 
2.º DAW – IES Polígono Sur  
Curso 2026/2027

## 1. Descripción

En esta rama se desarrolla la operación de creación del CRUD de seis modelos de AniAccess mediante formularios de Django.

Los formularios permiten introducir información, validar los datos y guardar nuevos registros en la base de datos.

## 2. Modelos utilizados

- Anime.
- Plataforma.
- Usuario.
- Valoracion.
- Insignia.
- Colaboracion.

## 3. Archivos creados y modificados

- `AniAccess/forms.py`: formularios, widgets y validaciones.
- `AniAccess/views.py`: vistas de creación.
- `AniAccess/urls.py`: rutas de acceso a los formularios.
- `AniAccess/templates/AniAccess/crud/crear.html`: plantilla reutilizable.
- `AniAccess/templates/AniAccess/crud/menu_crear.html`: menú de creación.
- `AniAccess/templates/AniAccess/navbar.html`: enlace de navegación.
- `AniAccess/static/AniAccess/css/estilos.css`: estilos de los formularios.

## 4. Validaciones

### Anime

- El título debe tener al menos tres caracteres.
- La sinopsis debe tener al menos diez caracteres.
- El título debe ser único.
- El año de estreno debe estar entre 1900 y 2100.
- El número de episodios no puede ser negativo.
- La imagen debe tener un formato válido y no superar los 5 MB.

### Plataforma

- El nombre debe tener al menos dos caracteres.
- La descripción debe tener al menos diez caracteres.
- El nombre debe ser único.
- La dirección web debe ser una URL válida.
- El logotipo debe ser una imagen válida y no superar los 5 MB.

### Usuario

- El nombre de usuario debe tener al menos tres caracteres.
- El nombre de usuario debe ser único.
- El correo electrónico debe tener un formato válido y ser único.
- La fecha de nacimiento no puede ser futura.

### Valoracion

- La puntuación debe estar entre 1 y 5.
- La valoración del audio debe estar entre 1 y 5.
- La valoración de subtítulos debe estar entre 1 y 5.
- La accesibilidad general debe estar entre 1 y 5.
- La precisión de accesibilidad debe estar entre 1 y 5.
- El usuario y el anime deben existir en la base de datos.

### Insignia

- El nombre debe tener al menos tres caracteres.
- La descripción debe tener al menos diez caracteres.
- El nombre debe ser único.
- Los puntos necesarios y las colaboraciones necesarias no pueden ser negativos.
- El icono debe ser una imagen válida y no superar los 5 MB.

### Colaboracion

- El título debe tener al menos tres caracteres.
- La descripción debe tener al menos diez caracteres.
- El voluntario debe existir en la base de datos.
- El estado y el tipo deben pertenecer a las opciones del modelo.
- Los puntos obtenidos no pueden ser negativos.
- El archivo no puede superar los 5 MB.
- Las extensiones permitidas son PDF, TXT, SRT y VTT.

Los formularios también aplican las restricciones de obligatoriedad, longitud máxima y tipo de dato definidas en los modelos.

Los errores se muestran junto al campo correspondiente y los datos incorrectos no se guardan.

## 5. Widgets utilizados

| Modelo | Campo | Widget |
|---|---|---|
| Anime | sinopsis | Textarea |
| Plataforma | web | URLInput |
| Usuario | fecha_nacimiento | DateInput |
| Valoracion | puntuacion | NumberInput |
| Insignia | activa | CheckboxInput |
| Colaboracion | estado | Select |

También se utilizan widgets de fecha y hora y de subida de archivos.

## 6. Imágenes y archivos

Los formularios permiten subir los siguientes recursos:

- Portadas de anime.
- Logotipos de plataformas.
- Iconos de insignias.
- Archivos de colaboraciones.

Para recoger estos archivos se utiliza `request.FILES` y el atributo `enctype="multipart/form-data"`.

La visualización de los archivos se completará en la rama CRUD_Leer.

## 7. Enlaces de acceso

Es necesario iniciar sesión con un usuario administrador.

- Menú: http://127.0.0.1:8000/crud/crear/
- Anime: http://127.0.0.1:8000/crud/crear/anime/
- Plataforma: http://127.0.0.1:8000/crud/crear/plataforma/
- Usuario: http://127.0.0.1:8000/crud/crear/usuario/
- Valoración: http://127.0.0.1:8000/crud/crear/valoracion/
- Insignia: http://127.0.0.1:8000/crud/crear/insignia/
- Colaboración: http://127.0.0.1:8000/crud/crear/colaboracion/

## 8. Seguridad

Los formularios utilizan el método POST y protección CSRF.

Las vistas de creación están restringidas a usuarios administradores mediante el decorador `staff_member_required`.

## 9. Relación con la rúbrica

| Requisito | Puntuación |
|---|---:|
| Crear Anime | 0,5 |
| Crear Plataforma | 0,5 |
| Crear Usuario | 0,5 |
| Crear Valoracion | 0,5 |
| Crear Insignia | 0,5 |
| Crear Colaboracion | 0,5 |
| Total de la operación Crear | 3 puntos |

Esta rama incluye los seis widgets diferentes y las validaciones de los formularios exigidas en el enunciado.

## 10. Conclusión

Esta rama desarrolla la creación de registros de seis modelos de AniAccess utilizando ModelForm, validaciones de Django, plantillas reutilizables y formularios con soporte para archivos multimedia.

Las operaciones de búsqueda, actualización y eliminación se desarrollarán en sus respectivas ramas antes de integrarlas en la rama CRUD.