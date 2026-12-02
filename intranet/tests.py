from django.test import TestCase
from .models import Funcionario

class FuncionarioCRUDTest(TestCase):
    def setUp(self):
        self.funcionario = Funcionario.objects.create(
            nome='Carlos',
            sobrenome='Silva',
            cargo='Analista',
            cpf='12345678901',
            telefone='21988887777',
            email='carlos@email.com'
        )

    def test_create(self): # C - Create
        self.assertEqual(Funcionario.objects.count(), 1)
        self.assertTrue(self.funcionario.registro_ponto) # default=True
        self.assertEqual(str(self.funcionario), 'Carlos Silva') # __str__

    def test_read(self): # R - Read
        func = Funcionario.objects.get(cpf='12345678901')
        self.assertEqual(func.cargo, 'Analista')

    def test_update(self): # U - Update
        self.funcionario.telefone = '21999990000'
        self.funcionario.save()
        self.funcionario.refresh_from_db()
        self.assertEqual(self.funcionario.telefone, '21999990000')

    def test_delete(self): # D - Delete
        self.funcionario.delete()
        self.assertEqual(Funcionario.objects.count(), 0)

    def test_exclusao_logica(self):
        self.funcionario.registro_ponto = False
        self.funcionario.save()
        self.assertEqual(Funcionario.objects.filter(registro_ponto=True).count(), 0)
        self.assertEqual(Funcionario.objects.count(), 1) # continua no banco
