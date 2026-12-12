# AniAccess – CRUD Actualizar

## Autor

Jesús Fernández  
Álvaro Lorenzo
2.º DAW – IES Polígono Sur  
Curso 2026/2027

## 1. Descripción

En esta rama se desarrolla la operación de actualización del CRUD de seis modelos de AniAccess.

La aplicación permite seleccionar un registro existente, visualizar sus datos actuales, modificar su información y guardar los cambios en la base de datos.

Esta rama es independiente de CRUD_Crear, CRUD_Leer y CRUD_Eliminar.

## 2. Modelos utilizados

- Anime.
- Plataforma.
- Usuario.
- Valoracion.
- Insignia.
- Colaboracion.

## 3. Archivos creados y modificados

- `AniAccess/forms.py`: formularios de actualización, widgets y validaciones.
- `AniAccess/views.py`: listados y vistas de actualización.
- `AniAccess/urls.py`: rutas con parámetros para identificar los registros.
- `AniAccess/templates/AniAccess/crud/menu_actualizar.html`: menú de actualización.
- `AniAccess/templates/AniAccess/crud/listado_actualizar.html`: selección de registros.
- `AniAccess/templates/AniAccess/crud/actualizar.html`: formulario de modificación.
- `AniAccess/templates/AniAccess/navbar.html`: enlace de navegación.
- `AniAccess/static/AniAccess/css/estilos.css`: estilos de formularios, tarjetas e imágenes.

## 4. Funcionamiento

El usuario selecciona uno de los seis modelos desde el menú de actualización.

La aplicación muestra los registros disponibles y permite seleccionar el objeto que se desea modificar.

Mediante el parámetro ID de la URL se obtiene el objeto utilizando `get_object_or_404()`.

El formulario se inicializa mediante `instance=objeto`, permitiendo cargar los datos actuales y modificar el registro existente sin crear uno nuevo.

Después de validar los datos, se guardan las modificaciones mediante `save()` y se muestra un mensaje de confirmación.

## 5. Validaciones

### Anime

- El título debe tener al menos tres caracteres.
- La sinopsis debe tener al menos diez caracteres.
- El título debe ser único respecto a los demás animes.
- El año de estreno debe estar entre 1900 y 2100.
- El número de episodios no puede ser negativo.
- La imagen debe tener un formato válido y no superar los 5 MB.

### Plataforma

- El nombre debe tener al menos dos caracteres.
- La descripción debe tener al menos diez caracteres.
- El nombre debe ser único respecto a las demás plataformas.
- La dirección web debe tener un formato URL válido.
- El logotipo debe ser una imagen válida y no superar los 5 MB.

### Usuario

- El nombre de usuario debe tener al menos tres caracteres.
- El nombre de usuario debe ser único respecto a los demás usuarios.
- El correo electrónico debe tener un formato válido y ser único respecto a los demás usuarios.
- La fecha de nacimiento no puede ser futura.

### Valoracion

- La puntuación debe estar entre 1 y 5.
- La valoración del audio debe estar entre 1 y 5.
- La valoración de subtítulos debe estar entre 1 y 5.
- La accesibilidad general debe estar entre 1 y 5.
- La precisión de accesibilidad debe estar entre 1 y 5 y respetar la precisión decimal del modelo.
- El usuario y el anime seleccionados deben existir.

### Insignia

- El nombre debe tener al menos tres caracteres.
- La descripción debe tener al menos diez caracteres.
- El nombre debe ser único respecto a las demás insignias.
- Los puntos necesarios no pueden ser negativos.
- Las colaboraciones necesarias no pueden ser negativas.
- El icono debe ser una imagen válida y no superar los 5 MB.

### Colaboracion

- El título debe tener al menos tres caracteres.
- La descripción debe tener al menos diez caracteres.
- El voluntario seleccionado debe existir.
- El tipo y el estado deben pertenecer a las opciones definidas en el modelo.
- Los puntos obtenidos no pueden ser negativos.
- Las fechas introducidas deben tener un formato válido.
- El archivo no puede superar los 5 MB.
- Las extensiones permitidas son PDF, TXT, SRT y VTT.

Los formularios también aplican las restricciones de obligatoriedad, longitud máxima y tipo de dato definidas en los modelos.

Los errores de validación se muestran junto al campo correspondiente. Si el formulario no es válido, no se guardan las modificaciones.

## 6. Widgets utilizados

| Modelo | Campo | Widget |
|---|---|---|
| Anime | sinopsis | Textarea |
| Plataforma | web | URLInput |
| Usuario | fecha_nacimiento | DateInput |
| Valoracion | puntuacion | NumberInput |
| Insignia | activa | CheckboxInput |
| Colaboracion | estado | Select |

También se utilizan los widgets DateTimeInput para las fechas de colaboración y ClearableFileInput para modificar o eliminar archivos e imágenes asociados.

## 7. Imágenes y archivos

La aplicación permite visualizar y modificar:

- Portadas de anime.
- Logotipos de plataformas.
- Iconos de insignias.
- Archivos de colaboraciones.

Para recoger los archivos se utiliza `request.FILES` y el atributo `enctype="multipart/form-data"`.

Si no se selecciona un nuevo archivo, se conserva el anterior, salvo que se marque la opción de eliminarlo.

Si se produce un error de validación, se muestra un aviso indicando que el usuario debe volver a seleccionar el nuevo archivo antes de enviar el formulario.

La sustitución o eliminación de la referencia a un archivo no implica necesariamente el borrado físico del archivo anterior del almacenamiento.

## 8. Enlaces de acceso

Es necesario iniciar sesión con un usuario administrador.

### Menú principal

- http://127.0.0.1:8000/crud/actualizar/

### Listados de registros

- Anime: http://127.0.0.1:8000/crud/actualizar/anime/
- Plataforma: http://127.0.0.1:8000/crud/actualizar/plataforma/
- Usuario: http://127.0.0.1:8000/crud/actualizar/usuario/
- Valoración: http://127.0.0.1:8000/crud/actualizar/valoracion/
- Insignia: http://127.0.0.1:8000/crud/actualizar/insignia/
- Colaboración: http://127.0.0.1:8000/crud/actualizar/colaboracion/

### Rutas de actualización

- `/crud/actualizar/anime/<id>/`
- `/crud/actualizar/plataforma/<id>/`
- `/crud/actualizar/usuario/<id>/`
- `/crud/actualizar/valoracion/<id>/`
- `/crud/actualizar/insignia/<id>/`
- `/crud/actualizar/colaboracion/<id>/`

El parámetro ID debe corresponder a un registro existente. Los listados permiten acceder directamente a cada formulario sin introducir manualmente el identificador.

## 9. Seguridad

Las vistas están restringidas a usuarios administradores mediante `staff_member_required`.

Las modificaciones se realizan mediante el método POST y los formularios utilizan protección CSRF.

Si se intenta acceder a un registro inexistente, se devuelve un error 404 mediante `get_object_or_404()`.

## 10. Relación con la rúbrica

| Requisito | Puntuación |
|---|---:|
| Actualizar Anime | 0,25 |
| Actualizar Plataforma | 0,25 |
| Actualizar Usuario | 0,25 |
| Actualizar Valoracion | 0,25 |
| Actualizar Insignia | 0,25 |
| Actualizar Colaboracion | 0,25 |
| Total de la operación Actualizar | 1,5 puntos |

Esta rama también incluye las validaciones, widgets y modificación de archivos multimedia solicitados en el enunciado.

## 11. Conclusión

Esta rama desarrolla la actualización de registros de seis modelos de AniAccess utilizando ModelForm, consultas mediante el ORM de Django, parámetros en las URL y plantillas reutilizables.

La aplicación permite modificar registros existentes, validar los datos introducidos y actualizar los recursos multimedia asociados.

Posteriormente, esta rama se integrará en la rama CRUD junto con las operaciones de creación, lectura y eliminación.