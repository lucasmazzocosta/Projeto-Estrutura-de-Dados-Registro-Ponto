# Banco de Registro de Ponto

Sistema de Registro de Ponto feito em Django para a avaliação de Estrutura de Dados do curso de Análise e Desenvolvimento de Sistemas.

O projeto permite cadastrar, consultar, atualizar e excluir registros de funcionários, além de controlar a situação do registro de ponto por meio do Portal Admin do Django. O sistema utiliza um único app, `intranet`, e o banco de dados SQLite.

## Integrantes

- Dimitri Mike
- Felipe Silveira
- Lucas Mazzo
- Juliana Nicolao
- Tatiana Oliveira

## Models

- **Funcionario**: `nome`, `sobrenome`, `cargo`, `data_entrada`, `cpf`, `registro_ponto`, `telefone`, `email`.

O CPF é único, os campos telefone e e-mail são opcionais e o campo `registro_ponto` é booleano, com valor inicial `True`.

## Como rodar

Abra o terminal na pasta que contém o arquivo `manage.py` e execute:

python manage.py runserver


Acesse [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) e entre com as credenciais do administrador.

Caso seja a primeira execução em outro computador, instale as dependências, aplique as migrações e crie um superusuário, se necessário:

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser


## Testes

Para executar os testes automatizados:

python manage.py test


O arquivo `intranet/tests.py` contém cinco testes: criação, consulta, atualização, exclusão e exclusão lógica (alteração de `registro_ponto` para `False`, mantendo o funcionário no banco de dados).
