from rest_framework import serializers
from .models import categoria, producto

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = categoria
        fields = ['id', 'nombre', 'descripcion']

class ProductoSerializer(serializers.ModelSerializer):
    categoria = CategoriaSerializer(read_only=True)

    class Meta:
        model = producto
        fields = ['id', 'nombre', 'descripcion', 'precio', 'categoria', 'marca']