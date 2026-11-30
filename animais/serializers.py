from rest_framework import serializers
from .models import Animal


class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = [
            'id',
            'nome',
            'especie',
            'porte',
            'idade_meses',
            'castrado',
            'status',
            'descricao',
            'criado_em'
        ]
        read_only_fields = ['id', 'criado_em']

    def validate_idade_meses(self, value):
        if value < 0:
            raise serializers.ValidationError("A idade em meses não pode ser negativa.")
        return value

    def validate_nome(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("O nome do animal deve ter pelo menos 2 caracteres.")
        return value.strip()
