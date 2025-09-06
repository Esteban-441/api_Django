from django.contrib import admin
from .models import categoria, producto,marca
# Register your models here.
admin.site.register(categoria)
admin.site.register(producto)
admin.site.register(marca)