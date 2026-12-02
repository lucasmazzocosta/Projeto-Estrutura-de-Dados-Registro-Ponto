from django.contrib import admin
from intranet import models

# Register your models here.

@admin.register(models.Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sobrenome', 'cpf', 'email', 'telefone', 'cargo', 'data_entrada', 'registro_ponto')
    search_fields = ('nome', 'sobrenome', 'cpf', 'email', 'telefone', 'cargo')
    list_filter = ('cargo', 'data_entrada', 'registro_ponto')