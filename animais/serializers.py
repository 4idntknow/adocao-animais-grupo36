from rest_framework import serializers
from .models import Animal

class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = '__all__'

    def validate_idade_meses(self, value):
        if value < 0:
            raise serializers.ValidationError("Idade não pode ser negativa.")
        return value

    def validate_nome(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Nome deve ter pelo menos 2 caracteres.")
        return value