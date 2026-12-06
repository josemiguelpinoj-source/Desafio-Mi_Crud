from django.shortcuts import redirect, render

from .models import Dato, Producto


# R · Leer: muestra todos los datos y todos los productos
def lista(request):
    datos = Dato.objects.all()
    productos = Producto.objects.all()
    contexto = {
        "datos": datos,
        "total": datos.count(),
        "productos": productos,
    }
    return render(request, "miapp/lista.html", contexto)

# C · Crear: muestra el formulario y, al enviarlo, guarda un dato nuevo
def crear(request):
    if request.method == "POST":
        Dato.objects.create(
            nombre=request.POST["nombre"],
            valor=request.POST["valor"],
        )
        return redirect("lista")
    return render(request, "miapp/crear.html")

# U · Actualizar: muestra el formulario con el dato y, al enviarlo, guarda los cambios
def editar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.nombre = request.POST["nombre"]
        dato.valor = request.POST["valor"]
        dato.save()
        return redirect("lista")
    return render(request, "miapp/editar.html", {"dato": dato})

# D · Eliminar: pide confirmación y, al confirmar, borra el dato
def eliminar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.delete()
        return redirect("lista")
    return render(request, "miapp/eliminar.html", {"dato": dato})
