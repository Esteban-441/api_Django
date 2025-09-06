from django.shortcuts import render

# Create your views here.
from rest_framework import response
from rest_framework import api_view
from .models import categoria, producto
from .serializer import CategoriaSerializer, ProductoSerializer


def listar_categorias(request):
    categorias = categoria.objects.all()
    serializer = CategoriaSerializer(categorias, many=True)
    return response.Response(serializer.data)


def listar_productos(request):
    productos = producto.objects.all()
    serializer = ProductoSerializer(productos, many=True)
    return response.Response(serializer.data)