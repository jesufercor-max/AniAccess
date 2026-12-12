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
# CRUD - ACTUALIZAR
# ==========================================

path(
    'crud/actualizar/',
    views.menu_actualizar,
    name='menu_actualizar'
),

# ANIME

path(
    'crud/actualizar/anime/',
    views.listado_actualizar_animes,
    name='listado_actualizar_animes'
),

path(
    'crud/actualizar/anime/<int:id>/',
    views.actualizar_anime,
    name='actualizar_anime'
),

# PLATAFORMA

path(
    'crud/actualizar/plataforma/',
    views.listado_actualizar_plataformas,
    name='listado_actualizar_plataformas'
),

path(
    'crud/actualizar/plataforma/<int:id>/',
    views.actualizar_plataforma,
    name='actualizar_plataforma'
),

# USUARIO

path(
    'crud/actualizar/usuario/',
    views.listado_actualizar_usuarios,
    name='listado_actualizar_usuarios'
),

path(
    'crud/actualizar/usuario/<int:id>/',
    views.actualizar_usuario,
    name='actualizar_usuario'
),

# VALORACION

path(
    'crud/actualizar/valoracion/',
    views.listado_actualizar_valoraciones,
    name='listado_actualizar_valoraciones'
),

path(
    'crud/actualizar/valoracion/<int:id>/',
    views.actualizar_valoracion,
    name='actualizar_valoracion'
),

# INSIGNIA

path(
    'crud/actualizar/insignia/',
    views.listado_actualizar_insignias,
    name='listado_actualizar_insignias'
),

path(
    'crud/actualizar/insignia/<int:id>/',
    views.actualizar_insignia,
    name='actualizar_insignia'
),

# COLABORACION

path(
    'crud/actualizar/colaboracion/',
    views.listado_actualizar_colaboraciones,
    name='listado_actualizar_colaboraciones'
),

path(
    'crud/actualizar/colaboracion/<int:id>/',
    views.actualizar_colaboracion,
    name='actualizar_colaboracion'
),
]