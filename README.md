# AniAccess – CRUD Leer

## Autor

Jesús Fernández Álvaro Lorenzo  
2.º DAW – IES Polígono Sur  
Curso 2026/2027

## 1. Descripción

En esta rama se desarrolla la operación de lectura del CRUD de seis modelos de AniAccess mediante formularios de búsqueda avanzada.

Cada formulario dispone de tres campos de búsqueda que pueden utilizarse individualmente o combinarse entre sí.

Esta rama es independiente de CRUD_Crear, CRUD_Actualizar y CRUD_Eliminar.

## 2. Modelos utilizados

- Anime.
- Plataforma.
- Usuario.
- Valoracion.
- Insignia.
- Colaboracion.

## 3. Archivos creados y modificados

- `AniAccess/forms.py`: formularios de búsqueda y validaciones.
- `AniAccess/views.py`: consultas y filtrado de resultados.
- `AniAccess/urls.py`: rutas de acceso a las búsquedas.
- `AniAccess/templates/AniAccess/crud/menu_leer.html`: menú de búsqueda.
- `AniAccess/templates/AniAccess/crud/leer.html`: formularios y resultados.
- `AniAccess/templates/AniAccess/navbar.html`: enlace de navegación.
- `AniAccess/static/AniAccess/css/estilos.css`: estilos de formularios y resultados.

## 4. Campos de búsqueda avanzada

| Modelo | Campo 1 | Campo 2 | Campo 3 |
|---|---|---|---|
| Anime | Título | Tipo | Año de estreno |
| Plataforma | Nombre | Web | Activa |
| Usuario | Nombre de usuario | Email | Fecha de nacimiento |
| Valoracion | Usuario | Anime | Puntuación |
| Insignia | Nombre | Puntos necesarios | Activa |
| Colaboracion | Título | Tipo | Estado |

En total se incluyen seis formularios y dieciocho campos de búsqueda.

Todos los campos son opcionales. Si no se introduce ningún filtro, se muestran todos los registros.

## 5. Validaciones

### Anime

- El título debe tener entre 2 y 150 caracteres cuando se introduce.
- El tipo debe tener entre 2 y 50 caracteres cuando se introduce.
- El año de estreno debe ser un número entero comprendido entre 1900 y 2100.

### Plataforma

- El nombre debe tener entre 2 y 100 caracteres cuando se introduce.
- La dirección web debe tener un formato URL válido.
- El estado debe corresponder a una de las opciones disponibles.

### Usuario

- El nombre de usuario debe tener entre 2 y 50 caracteres cuando se introduce.
- El correo electrónico debe tener un formato válido.
- La fecha de nacimiento debe tener un formato válido y no puede ser futura.

### Valoracion

- El usuario seleccionado debe existir en la base de datos.
- El anime seleccionado debe existir en la base de datos.
- La puntuación debe ser un número entero entre 1 y 5.

### Insignia

- El nombre debe tener entre 2 y 100 caracteres cuando se introduce.
- Los puntos necesarios deben ser un número entero mayor o igual que cero.
- El estado debe corresponder a una de las opciones disponibles.

### Colaboracion

- El título debe tener entre 2 y 150 caracteres cuando se introduce.
- El tipo debe pertenecer a las opciones definidas en el modelo.
- El estado debe pertenecer a las opciones definidas en el modelo.

Los errores se muestran junto al campo correspondiente. Si el formulario no es válido, no se muestran resultados de búsqueda.

## 6. Widgets utilizados

| Widget | Utilización |
|---|---|
| TextInput | Títulos, nombres y tipos |
| NumberInput | Año, puntuación y puntos necesarios |
| URLInput | Dirección web de plataformas |
| EmailInput | Correo electrónico de usuarios |
| DateInput | Fecha de nacimiento |
| Select | Estados, tipos, usuarios y animes |

Se utilizan seis tipos de widgets diferentes en los formularios de búsqueda.

## 7. Consultas realizadas

Las consultas utilizan el ORM de Django mediante los métodos:

- `all()`: obtener todos los registros.
- `filter()`: aplicar filtros.
- `order_by()`: ordenar los resultados.
- `none()`: devolver un conjunto vacío cuando existen errores.
- `icontains`: realizar búsquedas parciales sin distinguir mayúsculas y minúsculas.
- `iexact`: realizar búsquedas exactas sin distinguir mayúsculas y minúsculas.

Los filtros se aplican consecutivamente, permitiendo combinar varias condiciones mediante AND.

## 8. Imágenes y archivos

Los resultados permiten visualizar los recursos multimedia asociados a los modelos:

- Portadas de Anime.
- Logotipos de Plataforma.
- Iconos de Insignia.
- Archivos adjuntos de Colaboracion.

Las imágenes se muestran mediante la propiedad `.url` de los campos ImageField.

Los archivos de colaboración se pueden abrir mediante un enlace a su dirección multimedia.

Esta funcionalidad complementa la subida de archivos desarrollada en CRUD_Crear.

## 9. Enlaces de acceso

Es necesario iniciar sesión con un usuario administrador.

- Menú: http://127.0.0.1:8000/crud/leer/
- Anime: http://127.0.0.1:8000/crud/leer/anime/
- Plataforma: http://127.0.0.1:8000/crud/leer/plataforma/
- Usuario: http://127.0.0.1:8000/crud/leer/usuario/
- Valoración: http://127.0.0.1:8000/crud/leer/valoracion/
- Insignia: http://127.0.0.1:8000/crud/leer/insignia/
- Colaboración: http://127.0.0.1:8000/crud/leer/colaboracion/

## 10. Seguridad

Los formularios de búsqueda utilizan el método GET, puesto que no modifican información de la base de datos.

Las vistas están restringidas a usuarios administradores mediante `staff_member_required`.

Las consultas utilizan el ORM de Django.

## 11. Relación con la rúbrica

| Requisito | Puntuación |
|---|---:|
| Búsqueda avanzada de Anime | 0,5 |
| Búsqueda avanzada de Plataforma | 0,5 |
| Búsqueda avanzada de Usuario | 0,5 |
| Búsqueda avanzada de Valoracion | 0,5 |
| Búsqueda avanzada de Insignia | 0,5 |
| Búsqueda avanzada de Colaboracion | 0,5 |
| Total de la operación Leer | 3 puntos |

También se incluyen las validaciones, los widgets y la visualización de imágenes y archivos solicitados en el enunciado.

## 12. Conclusión

Esta rama permite consultar los seis modelos mediante búsquedas avanzadas, combinando tres campos por formulario y mostrando los resultados de forma organizada.

La rama funciona de manera independiente y posteriormente se integrará en la rama CRUD junto con las operaciones de creación, actualización y eliminación.