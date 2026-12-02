from django.db import models
from django.utils import timezone

# Create your models here.

class Funcionario(models.Model):
    nome = models.CharField(max_length=100)
    sobrenome = models.CharField(max_length=100)
    cargo = models.CharField(max_length=100)
    data_entrada = models.DateField(default=timezone.now)
    cpf = models.CharField(max_length=11, unique=True)
    registro_ponto = models.BooleanField(default=True)
    telefone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"