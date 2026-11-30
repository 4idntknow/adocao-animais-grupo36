from django.db import models

# Create your models here.
class Animal (models.Model):
    class Porte(models.TextChoices):
        PEQUENO = 'pequeno', 'Pequeno'
        MEDIO = 'medio', 'Médio'
        GRANDE = 'grande', 'Grande'

    class Status(models.TextChoices):
        DISPONIVEL = 'disponivel', 'Disponível'
        ADOTADO = 'adotado', 'Adotado'
        EM_PROCESSO = 'em_processo', 'Em Processo'


    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=100)
    porte = models.CharField(max_length=10, choices=Porte.choices)
    idade_meses = models.IntegerField()
    castrado = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.DISPONIVEL)
    descricao = models.TextField(max_length=1000, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} - {self.especie} - {self.porte} - {self.idade_meses} meses - {'Castrado' if self.castrado else 'Não Castrado'} - {self.status}"
