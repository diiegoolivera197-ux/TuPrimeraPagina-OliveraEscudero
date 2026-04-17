from django.urls import path
from blog import views

urlpatterns = [
    path('', views.inicio, name="inicio"),
    path('form-autor/', views.form_autor, name="form_autor"),
    path('buscar/', views.buscar, name="buscar"),
    path('buscar-post/', views.buscar_post, name="buscar_post"),
    path('form-post/', views.form_post, name="form_post"),
    path('form-categoria/', views.form_categoria, name="form_categoria"),
]
