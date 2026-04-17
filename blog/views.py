from django.shortcuts import render
from blog.models import Autor, Post, Categoria
from blog.forms import AutorForm, PostForm, CategoriaForm

def inicio(request):
    return render(request, "blog/inicio.html")

def form_autor(request):
    if request.method == "POST":
        miFormulario = AutorForm(request.POST)
        if miFormulario.is_valid():
            info = miFormulario.cleaned_data
            autor = Autor(nombre=info['nombre'], apellido=info['apellido'], email=info['email'])
            autor.save()
            return render(request, "blog/inicio.html")
    else:
        miFormulario = AutorForm()
    return render(request, "blog/form_autor.html", {"miFormulario": miFormulario})

def buscar(request):
    return render(request, "blog/buscar.html")

def buscar_post(request):
    if request.GET.get("titulo"):
        termino_buscado = request.GET["titulo"]
        resultados = Autor.objects.filter(apellido__icontains=termino_buscado)
        
        return render(request, "blog/resultados.html", {"posts": resultados, "query": termino_buscado})
    else:
        return render(request, "blog/buscar.html")

def form_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            info = form.cleaned_data
            Post.objects.create(titulo=info['titulo'], contenido=info['contenido'], fecha=info['fecha'])
            return render(request, "blog/inicio.html")
    return render(request, "blog/form_post.html", {"miFormulario": PostForm()})

def form_categoria(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            info = form.cleaned_data
            Categoria.objects.create(nombre=info['nombre'])
            return render(request, "blog/inicio.html")
    return render(request, "blog/form_categoria.html", {"miFormulario": CategoriaForm()})