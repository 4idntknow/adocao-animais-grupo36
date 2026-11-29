from django.db import models

class Animal(models.Model):
    ESPECIES = [
        ('cachorro', 'Cachorro'),
        ('gato', 'Gato'),
    ]
    PORTES = [
        ('pequeno', 'Pequeno'),
        ('medio', 'Médio'),
        ('grande', 'Grande'),
    ]
    STATUS = [
        ('disponivel', 'Disponível'),
        ('em_processo', 'Em Processo'),
        ('adotado', 'Adotado'),
    ]

    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIES)
    porte = models.CharField(max_length=20, choices=PORTES)
    idade_meses = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS, default='disponivel')

    def __str__(self):
        return self.nome