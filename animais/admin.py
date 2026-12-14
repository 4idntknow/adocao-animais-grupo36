from django.contrib import admin
from .models import Abrigo, Adocao, Adotante, Animal

# Register your models here.
@admin.register(Abrigo)
class AbrigoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'endereco', 'telefone', 'capacidade')
    list_filter = ('capacidade',)
    search_fields = ('nome', 'endereco', 'telefone')

@admin.register(Adotante)
class AdotanteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'cpf', 'telefone', 'possui_outros_animais')
    list_filter = ('possui_outros_animais',)
    search_fields = ('nome', 'cpf', 'telefone')

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'especie', 'porte', 'idade_meses', 'castrado', 'status', 'abrigo', 'criado_em')
    list_filter = ('especie', 'porte', 'status', 'castrado', 'abrigo')
    search_fields = ('nome', 'especie', 'descricao')
    readonly_fields = ('criado_em',)
    list_per_page = 20

@admin.register(Adocao)
class AdocaoAdmin(admin.ModelAdmin):
    list_display = ('id', 'animal', 'adotante','termo_assinado', 'data_adocao')
    list_filter = ('status','termo_assinado', 'data_adocao')
    search_fields = ('animal__nome', 'adotante__nome', 'adotante__cpf')
    readonly_fields = ('data_adocao',)
    list_per_page = 20