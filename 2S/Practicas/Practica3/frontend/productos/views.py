import requests
from django.shortcuts import render, redirect
from django.http import JsonResponse

API_URL = "http://127.0.0.1:5000/productos"

# Leer productos
def lista_productos(request):
    respuesta = requests.get(API_URL)
    productos = respuesta.json() if respuesta.status_code == 200 else []
    return render(request, 'productos/lista_productos.html', {'productos': productos})

# Crear producto
def crear_producto(request):
    if request.method == "POST":
        nombre = request.POST['nombre']
        categoria = request.POST['categoria']
        descripcion = request.POST['descripcion']
        precio = float(request.POST['precio'])
        stock = int(request.POST['stock'])
        fecha_vencimiento = request.POST['fecha_vencimiento']
        requests.post(API_URL, json={"nombre": nombre, "categoria": categoria, "descripcion": descripcion, "precio": precio, "stock": stock, "fecha_vencimiento": fecha_vencimiento})
        return redirect('lista_productos')
    return render(request, 'productos/crear_producto.html')

# Actualizar producto
def actualizar_producto(request, id):
    if request.method == "POST":
        nombre = request.POST['nombre']
        categoria = request.POST['categoria']
        descripcion = request.POST['descripcion']
        precio = float(request.POST['precio'])
        stock = int(request.POST['stock'])
        fecha_vencimiento = request.POST['fecha_vencimiento']
        requests.put(f"{API_URL}/{id}", json={"nombre": nombre, "categoria": categoria, "descripcion": descripcion, "precio": precio, "stock": stock, "fecha_vencimiento": fecha_vencimiento})
        return redirect('lista_productos')

    producto = requests.get(f"{API_URL}/{id}").json()
    return render(request, 'productos/actualizar_producto.html', {'producto': producto})

# Eliminar producto
def eliminar_producto(request, id):
    requests.delete(f"{API_URL}/{id}")
    return redirect('lista_productos')