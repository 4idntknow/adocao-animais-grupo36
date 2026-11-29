from rest_framework import serializers
from .models import Animal

class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = ['id', 'nome', 'especie', 'porte', 'sexo', 'idade', 'status', 'castrado', 'descricao', 'nome_tutor', 'telefone_tutor', 'criado_em']
        read_only_fields = ['id', 'criado_em']

    def validate_nome(self, value):
        nome = value.strip()
        if len(nome) < 2:
            raise serializers.ValidationError("O nome deve ter pelo menos 2 caracteres.")
        return nome

    def validate_nome_tutor(self, value):
        nome_tutor = value.strip()
        if len(nome_tutor) < 2:
            raise serializers.ValidationError("O nome do tutor deve ter pelo menos 2 caracteres.")
        return nome_tutor

    def validate_idade(self, value):
        if value < 0:
            raise serializers.ValidationError("A idade não pode ser negativa.")
        return value

    def validate_telefone_tutor(self, value):
        telefone = value.strip()
        if len(telefone) < 8:
            raise serializers.ValidationError("O telefone deve ter pelo menos 8 caracteres.")
        return telefone