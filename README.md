# TuPrimeraPagina + Olivera - Entrega Django

Este proyecto es una aplicación web de Blog desarrollada con **Django**, aplicando el patrón arquitectónico **MVT** (Model-View-Template) y diseñada con el framework **Bootstrap** para una interfaz profesional y responsiva.

## 🛠️ Tecnologías utilizadas
* **Python / Django** (Lógica de servidor)
* **SQLite** (Base de datos)
* **Bootstrap 5** (Diseño y Estilos)

## 📁 Clases en Models
1.  **Autor**: Almacena los datos personales de los redactores (Nombre, Apellido, Email).
2.  **Categoria**: Permite clasificar el contenido del blog.
3.  **Post**: Estructura principal de los artículos (Título, Contenido, Fecha).

## ✨ Funcionalidades destacadas
- **Interfaz "Pro"**: Diseño basado en componentes de Bootstrap (Navbars, Tablas y Cards).
- **Herencia de Plantillas**: Uso de un archivo `padre.html` para unificar el diseño en todo el sitio.
- **Formularios Dinámicos**: Carga de autores validada a través de `Django Forms`.
- **Búsqueda Filtrada**: Buscador de autores por apellido con visualización de resultados en tablas dinámicas.

## 🚀 Cómo probar el proyecto
1.  **Activar el entorno virtual**:
    `.\venv\Scripts\activate`
2.  **Preparar la Base de Datos** (opcional si ya está la db.sqlite3):
    `python manage.py migrate`
3.  **Ejecutar el servidor**:
    `python manage.py runserver`
4.  **Navegar por la web**:
    - **Inicio**: `http://127.0.0.1:8000/blog/`
    - **Cargar Autores**: `http://127.0.0.1:8000/blog/form-autor/`
    - **Buscador**: `http://127.0.0.1:8000/blog/buscar/`