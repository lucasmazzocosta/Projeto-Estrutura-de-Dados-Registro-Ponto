from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone

class Migrations(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Funcionario',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=100)),
                ('sobrenome', models.CharField(max_length=100)),
                ('cargo', models.CharField(max_length=100)),
                ('data_entrada', models.DateField(default=django.utils.timezone.now)),
                ('cpf', models.CharField(max_length=11, unique=True)),
                ('registro_ponto', models.BooleanField(default=True)),
                ('telefone', models.CharField(blank=True, max_length=15, null=True)),
                ('email', models.EmailField(blank=True, max_length=254, null=True)),
            ],
        ),
    ]