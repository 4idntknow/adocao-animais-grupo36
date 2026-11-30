from django.contrib import admin
from .models import Animal

# Register your models here.
@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'especie', 'porte', 'idade_meses', 'castrado', 'status', 'criado_em')
    list_filter = ('especie','porte', 'status', 'castrado')
    search_fields = ('nome', 'especie', 'descricao')