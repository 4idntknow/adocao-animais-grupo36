from rest_framework import serializers
from .models import Animal, Abrigo, Adotante, Adocao

class AbrigoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Abrigo
        fields = ['id', 'nome', 'cidade', 'estado', 'telefone', 'email', 'website', 'capacidade_maxima', 'ativo', 'criado_em']
        read_only_fields = ['id', 'criado_em']

class AdotanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Adotante
        fields = ['id', 'nome', 'cpf', 'email', 'telefone', 'cidade', 'estado', 'perfil_aprovado', 'observacoes', 'criado_em']
        read_only_fields = ['id', 'criado_em']

    def validate_cpf(self, value):
        if len(value) != 11 or not value.isdigit():
            raise serializers.ValidationError("CPF deve ter 11 dígitos.")
        return value

class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = ['id', 'nome', 'especie', 'porte', 'idade_meses', 'castrado', 'status', 'descricao', 'abrigo', 'criado_em']
        read_only_fields = ['id', 'criado_em']

    def validate_idade_meses(self, value):
        if value < 0:
            raise serializers.ValidationError("A idade deve ser maior ou igual a 0.")
        return value

    def validate(self, dados):
        nome = dados.get('nome', self.instance.nome if self.instance else None)
        especie = dados.get('especie', self.instance.especie if self.instance else None)
        if nome and especie:
            qs = Animal.objects.filter(nome__iexact=nome, especie__iexact=especie)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise serializers.ValidationError("Animal já existe na base de dados.")
        return dados

class AdocaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Adocao
        fields = ['id', 'animal', 'adotante', 'abrigo', 'codigo', 'data_adocao', 'status', 'observacoes']
        read_only_fields = ['id', 'data_adocao']

    def validate(self, dados):
        animal = dados.get('animal', self.instance.animal if self.instance else None)
        abrigo = dados.get('abrigo', self.instance.abrigo if self.instance else None)
        if animal and animal.status == 'adotado':
            if not self.instance or self.instance.animal != animal:
                raise serializers.ValidationError("Animal já adotado.")
        if animal and abrigo and animal.abrigo != abrigo:
            raise serializers.ValidationError("Abrigo da adoção diferente do abrigo do animal.")
        return dados
