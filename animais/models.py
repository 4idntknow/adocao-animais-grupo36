from django.db import models

class Animal(models.Model):
    ESPECIE_CHOICES = [
        ('cachorro', 'Cachorro'),
        ('gato', 'Gato'),
    ]

    PORTE_CHOICES = [
        ('pequeno', 'Pequeno'),
        ('medio', 'Médio'),
        ('grande', 'Grande'),
    ]

    SEXO_CHOICES = [
        ('macho', 'Macho'),
        ('femea', 'Fêmea'),
    ]

    STATUS_CHOICES = [
        ('disponivel', 'Disponível'),
        ('adotado', 'Adotado'),
    ]

    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIE_CHOICES)
    porte = models.CharField(max_length=20, choices=PORTE_CHOICES)
    sexo = models.CharField(max_length=10, choices=SEXO_CHOICES)
    idade = models.IntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='disponivel')
    castrado = models.BooleanField(default=False)
    descricao = models.TextField(blank=True)
    nome_tutor = models.CharField(max_length=100)
    telefone_tutor = models.CharField(max_length=20)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return self.nome