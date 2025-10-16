from django.shortcuts import render, get_object_or_404
from .models import Producto

def lista_productos(request):
    productos = Producto.objects.all()
    context = {
        'productos': productos,
        'titulo': 'Todos los Productos',
    }
    return render(request, 'productos/lista_productos.html', context)

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    context = {
        'producto': producto,
    }
    return render(request, 'productos/detalle_producto.html', context)