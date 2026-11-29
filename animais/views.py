from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Animal
from .serializers import AnimalSerializer

class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['especie', 'porte', 'status']

    @action(detail=True, methods=['post'])
    def adotar(self, request, pk=None):
        animal = self.get_object()
        if animal.status not in ['disponivel', 'em_processo']:
            return Response(
                {'erro': 'Animal não pode ser adotado'},
                status=status.HTTP_400_BAD_REQUEST
            )
        animal.status = 'adotado'
        animal.save()
        return Response({'status': 'Animal adotado com sucesso!'})