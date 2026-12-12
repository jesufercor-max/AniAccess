from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('animes/', views.catalogo_animes, name='catalogo_animes'),
    path('animes/<int:id>/', views.detalle_anime, name='detalle_anime'),
    path('plataformas/', views.comparador_plataformas, name='comparador_plataformas'),
    path('accesibilidad/', views.buscador_accesibilidad, name='buscador_accesibilidad'),
    path('usuarios/<str:nombre>/favoritos/', views.animes_favoritos, name='animes_favoritos'),
    path('usuarios/<str:nombre>/', views.perfil_usuario, name='perfil_usuario'),
    path('ranking-accesibilidad/', views.ranking_accesibilidad, name='ranking_accesibilidad'),
    path('voluntariado/', views.ranking_voluntarios, name='ranking_voluntarios'),
    path('voluntariado/insignias/', views.catalogo_insignias, name='catalogo_insignias'),
    path('voluntariado/colaboraciones/<int:id>/<str:estado>/', views.detalle_colaboracion, name='detalle_colaboracion'),
# ==========================================
# CRUD - ELIMINAR
# ==========================================

path(
    'crud/eliminar/',
    views.menu_eliminar,
    name='menu_eliminar'
),

# ANIME

path(
    'crud/eliminar/anime/',
    views.listado_eliminar_animes,
    name='listado_eliminar_animes'
),

path(
    'crud/eliminar/anime/<int:id>/',
    views.eliminar_anime,
    name='eliminar_anime'
),

# PLATAFORMA

path(
    'crud/eliminar/plataforma/',
    views.listado_eliminar_plataformas,
    name='listado_eliminar_plataformas'
),

path(
    'crud/eliminar/plataforma/<int:id>/',
    views.eliminar_plataforma,
    name='eliminar_plataforma'
),

# USUARIO

path(
    'crud/eliminar/usuario/',
    views.listado_eliminar_usuarios,
    name='listado_eliminar_usuarios'
),

path(
    'crud/eliminar/usuario/<int:id>/',
    views.eliminar_usuario,
    name='eliminar_usuario'
),

# VALORACION

path(
    'crud/eliminar/valoracion/',
    views.listado_eliminar_valoraciones,
    name='listado_eliminar_valoraciones'
),

path(
    'crud/eliminar/valoracion/<int:id>/',
    views.eliminar_valoracion,
    name='eliminar_valoracion'
),

# INSIGNIA

path(
    'crud/eliminar/insignia/',
    views.listado_eliminar_insignias,
    name='listado_eliminar_insignias'
),

path(
    'crud/eliminar/insignia/<int:id>/',
    views.eliminar_insignia,
    name='eliminar_insignia'
),

# COLABORACION

path(
    'crud/eliminar/colaboracion/',
    views.listado_eliminar_colaboraciones,
    name='listado_eliminar_colaboraciones'
),

path(
    'crud/eliminar/colaboracion/<int:id>/',
    views.eliminar_colaboracion,
    name='eliminar_colaboracion'
),
]