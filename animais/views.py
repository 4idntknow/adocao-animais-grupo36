from django.db.models import Count, ProtectedError
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Animal, Abrigo, Adotante, Adocao
from .serializers import AnimalSerializer, AbrigoSerializer, AdotanteSerializer, AdocaoSerializer


class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['especie', 'porte', 'status', 'abrigo']
    search_fields = ['nome', 'especie', 'descricao']
    ordering_fields = ['nome', 'especie', 'porte', 'idade_meses', 'status', 'criado_em']
    ordering = ['nome']

    @action(detail=True, methods=['post'])
    def adotar(self, request, pk=None):
        animal = self.get_object()
        if animal.status not in ['disponivel', 'em_processo']:
            return Response({'erro': 'Animal não pode ser adotado.'}, status=status.HTTP_409_CONFLICT)
        animal.status = 'adotado'
        animal.save()
        return Response(self.get_serializer(animal).data)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({'erro': 'Não é possível excluir, existem registros vinculados.'}, status=status.HTTP_409_CONFLICT)


class AbrigoViewSet(viewsets.ModelViewSet):
    queryset = Abrigo.objects.all()
    serializer_class = AbrigoSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['capacidade']
    search_fields = ['nome', 'endereco', 'telefone']
    ordering_fields = ['nome', 'capacidade']
    ordering = ['nome']

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({'erro': 'Abrigo em uso: ainda há animais vinculados a ele.'}, status=status.HTTP_409_CONFLICT)


class AdotanteViewSet(viewsets.ModelViewSet):
    queryset = Adotante.objects.all()
    serializer_class = AdotanteSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['possui_outros_animais']
    search_fields = ['nome', 'cpf', 'telefone']
    ordering_fields = ['nome']
    ordering = ['nome']

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({'erro': 'Adotante em uso: existem adoções vinculadas a ele.'}, status=status.HTTP_409_CONFLICT)


class AdocaoViewSet(viewsets.ModelViewSet):
    queryset = Adocao.objects.all()
    serializer_class = AdocaoSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'adotante', 'animal', 'termo_assinado']
    search_fields = ['observacoes', 'animal__nome', 'adotante__nome']
    ordering_fields = ['data_adocao', 'status']
    ordering = ['-data_adocao']

    def perform_create(self, serializer):
        adocao = serializer.save()
        if adocao.status in ['aprovada', 'concluida']:
            adocao.animal.status = 'adotado'
            adocao.animal.save()

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response({'erro': 'Não é possível excluir, existem registros vinculados.'}, status=status.HTTP_409_CONFLICT)


@api_view(['GET'])
def resumo(request):
    dados = {'total': Animal.objects.count()}
    for campo in ['status', 'especie', 'porte']:
        dados['por_' + campo] = (Animal.objects.values(campo).annotate(total=Count('id')).order_by(campo))
    return Response(dados)
