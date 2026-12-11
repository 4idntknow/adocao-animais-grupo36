from django.db import models

# Create your models here.
class Abrigo(models.Model):
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=200)
    telefone = models.CharField(max_length=20)
    capacidade = models.PositiveIntegerField()

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} (Capacidade: {self.capacidade})"

class Adotante(models.Model):
    nome = models.CharField(max_length=120)
    cpf = models.CharField(max_length=11, unique=True)
    telefone = models.CharField(max_length=15)
    possui_outros_animais = models.BooleanField(default=False)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} (CPF: {self.cpf})"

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
    status = models.CharField(
        max_length=20, 
        choices=Status.choices, 
        default=Status.DISPONIVEL
        )
    descricao = models.TextField(max_length=1000, blank=True)
    abrigo = models.ForeignKey(
        Abrigo,
        on_delete=models.PROTECT,
        related_name='animais',
        null=True,
        blank=True
        )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} - {self.especie} - {self.porte} - {self.idade_meses} meses - {'Castrado' if self.castrado else 'Não Castrado'} - {self.status}"

class Adocao(models.Model):
    class Status(models.TextChoices):
        EM_ANALISE = 'em_analise', 'Em Análise'
        APROVADA = 'aprovada', 'Aprovada'
        CONCLUIDA = 'concluida', 'Concluída'
        CANCELADA = 'cancelada', 'Cancelada'

    animal = models.ForeignKey(
        Animal,
        on_delete=models.PROTECT,
        related_name='adocoes'
    )

    adotante = models.ForeignKey(
        Adotante,
        on_delete=models.PROTECT,
        related_name='adocoes'
    )

    data_adocao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.EM_ANALISE
    )
    termo_assinado = models.BooleanField(default=False)
    observacoes = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['-data_adocao']

    def __str__(self):
        return f"{self.animal.nome} - {self.adotante.nome} ({self.get_status_display()})"
