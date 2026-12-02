from django.db.models import Count
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Animal
from .serializers import AnimalSerializer


class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ['especie', 'porte', 'status']

    search_fields = ['nome', 'especie', 'descricao']

    ordering_fields = [
        'nome',
        'especie',
        'porte',
        'idade_meses',
        'status',
        'criado_em'
    ]

    ordering = ['nome']

    @action(detail=True, methods=['post'])
    def adotar(self, request, pk=None):
        animal = self.get_object()
        if animal.status not in ['disponivel', 'em_processo']:
            return Response(
                {'erro': 'Animal não pode ser adotado.'},
                status=status.HTTP_409_CONFLICT
            )
        animal.status = 'adotado'
        animal.save()
        return Response(self.get_serializer(animal).data)
        
@api_view(['GET'])
def resumo(request):
    dados = {'total': Animal.objects.count()}

    for campo in ['status', 'especie', 'porte']:
        dados['por_' + campo] = (
            Animal.objects.values(campo)
            .annotate(total=Count('id'))
            .order_by(campo)
        )

    return Response(dados)
