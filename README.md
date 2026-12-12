# AniAccess – CRUD Eliminar

## Autor

Jesús Fernández 
Álvaro Lorenzo
2.º DAW – IES Polígono Sur  
Curso 2026/2027

## 1. Descripción

En esta rama se desarrolla la operación de eliminación del CRUD de seis modelos de AniAccess.

La aplicación permite visualizar los registros existentes, seleccionar el objeto que se desea eliminar y confirmar la operación antes de modificar la base de datos.

Esta rama es independiente de CRUD_Crear, CRUD_Leer y CRUD_Actualizar.

## 2. Modelos utilizados

- Anime.
- Plataforma.
- Usuario.
- Valoracion.
- Insignia.
- Colaboracion.

## 3. Archivos creados y modificados

- `AniAccess/views.py`: listados y vistas de eliminación.
- `AniAccess/urls.py`: rutas con parámetros para identificar los registros.
- `AniAccess/templates/AniAccess/crud/menu_eliminar.html`: menú de eliminación.
- `AniAccess/templates/AniAccess/crud/listado_eliminar.html`: selección de registros.
- `AniAccess/templates/AniAccess/crud/eliminar.html`: pantalla de confirmación.
- `AniAccess/templates/AniAccess/navbar.html`: enlace de navegación.
- `AniAccess/static/AniAccess/css/estilos.css`: estilos de tarjetas, botones y avisos.

## 4. Funcionamiento

El usuario selecciona uno de los seis modelos desde el menú de eliminación.

La aplicación obtiene los registros mediante el ORM de Django y los muestra en un listado.

Cada registro dispone de un botón que permite acceder a una pantalla de confirmación mediante su identificador.

La vista obtiene el registro utilizando `get_object_or_404()`.

Si el usuario confirma la eliminación, se realiza una petición POST y se ejecuta el método `delete()`.

Después de realizar la operación, la aplicación redirige al listado correspondiente y muestra un mensaje informativo.

Si el usuario cancela la operación, el registro permanece en la base de datos.

## 5. Validaciones y control de errores

La operación de eliminación no requiere formularios de introducción de datos ni widgets adicionales.

Se incluyen los siguientes controles:

- Comprobación de la existencia del registro mediante `get_object_or_404()`.
- Confirmación previa a la eliminación.
- Comprobación del método POST.
- Protección CSRF.
- Restricción de acceso a usuarios administradores.
- Control de excepciones ProtectedError y RestrictedError.
- Mensajes de confirmación o error.

## 6. Relaciones entre modelos

Django aplica el comportamiento definido mediante `on_delete` en las relaciones de los modelos.

Cuando una relación utiliza CASCADE, pueden eliminarse también los registros dependientes.

Cuando existen relaciones protegidas o restringidas, la aplicación controla las excepciones correspondientes y muestra un mensaje de error.

La pantalla de confirmación advierte al usuario de las posibles consecuencias de la eliminación.

## 7. Imágenes y archivos

Los listados y las pantallas de confirmación permiten visualizar:

- Portadas de anime.
- Logotipos de plataformas.
- Iconos de insignias.
- Archivos adjuntos de colaboraciones.

Estos recursos ayudan a identificar correctamente el registro antes de eliminarlo.

La eliminación de un registro no implica automáticamente el borrado físico de sus archivos multimedia del almacenamiento.

## 8. Enlaces de acceso

Es necesario iniciar sesión con un usuario administrador.

### Menú principal

- http://127.0.0.1:8000/crud/eliminar/

### Listados de registros

- Anime: http://127.0.0.1:8000/crud/eliminar/anime/
- Plataforma: http://127.0.0.1:8000/crud/eliminar/plataforma/
- Usuario: http://127.0.0.1:8000/crud/eliminar/usuario/
- Valoración: http://127.0.0.1:8000/crud/eliminar/valoracion/
- Insignia: http://127.0.0.1:8000/crud/eliminar/insignia/
- Colaboración: http://127.0.0.1:8000/crud/eliminar/colaboracion/

### Rutas de confirmación

- `/crud/eliminar/anime/<id>/`
- `/crud/eliminar/plataforma/<id>/`
- `/crud/eliminar/usuario/<id>/`
- `/crud/eliminar/valoracion/<id>/`
- `/crud/eliminar/insignia/<id>/`
- `/crud/eliminar/colaboracion/<id>/`

El identificador debe corresponder a un registro existente.

## 9. Seguridad

Las vistas están restringidas mediante `staff_member_required`.

Las peticiones GET permiten visualizar los registros y acceder a las pantallas de confirmación, pero no realizan eliminaciones.

Las eliminaciones únicamente se ejecutan mediante peticiones POST protegidas con CSRF.

## 10. Relación con la rúbrica

| Requisito | Puntuación |
|---|---:|
| Eliminar Anime | 0,25 |
| Eliminar Plataforma | 0,25 |
| Eliminar Usuario | 0,25 |
| Eliminar Valoracion | 0,25 |
| Eliminar Insignia | 0,25 |
| Eliminar Colaboracion | 0,25 |
| Total de la operación Eliminar | 1,5 puntos |

## 11. Conclusión

Esta rama desarrolla la eliminación de registros de seis modelos de AniAccess mediante el ORM de Django, parámetros en las URL y plantillas reutilizables.

Se incluye una pantalla de confirmación, control de excepciones y mensajes informativos para evitar eliminaciones accidentales y gestionar las restricciones de la base de datos.

Posteriormente, esta rama se integrará en la rama CRUD junto con las operaciones de creación, lectura y actualización.