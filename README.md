# Aluguel de Patinetes - Equipe 22

Projeto back-end feito em Python com Django e Django REST Framework para gerenciar o aluguel de patinetes elétricos.

## Equipe

- **Eduane Silva da Conceição** - Documentação (README.md) e organização do repositório
- **Joaquim Lourenço** - Liderança, integração do repositório e revisão geral
- **Rômulo Marinho Mendes** - Views, filtros, ação iniciar_corrida e rota resumo
- **Marlyson Sousa Pereira** - Model, serializers, migrations e Django Admin
- **Naira Vitória Rosa Costa** - Testes e coleção da API no Postman

## Tecnologias

- Python 3
- Django 6.1.3
- Django REST Framework
- SQLite

## Como rodar o projeto

1. Clonar o repositório e entrar na pasta:
```bash
git clone [https://github.com/joaquin71sg/aluguel_de_patinetes--equipe22backend.git](https://github.com/joaquin71sg/aluguel_de_patinetes--equipe22backend.git)
cd aluguel_de_patinetes--equipe22backend
```

2. Criar e ativar o ambiente virtual:
```bash
python -m venv venv
# Windows:
.\venv\Scripts\Activate.ps1
# Linux/Mac:
source venv/bin/activate
```

3. Instalar as dependências:
```bash
pip install django djangorestframework
```

4. Rodar as migrations e subir o servidor:
```bash
cd aluguelpatinetes
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

A API vai rodar em `http://127.0.0.1:8000/api/patinetes/` e o admin em `http://127.0.0.1:8000/admin/`.

## Modelo Patinete

Campos principais cadastrados no banco:
- `codigo`: texto único (salvo em maiúsculo e sem espaços extras)
- `modelo`: nome/modelo do patinete
- `bateria_percentual`: inteiro de 0 a 100 (padrão 100)
- `em_uso`: booleano (`False` por padrão)
- `localizacao`: onde o patinete está
- `total_km`: quilometragem rodada (padrão 0)
- `data_cadastro`: preenchida automaticamente

## Endpoints da API

- `GET /api/patinetes/` — lista os patinetes (aceita `?em_uso=true/false` e `?bateria_minima=50`)
- `POST /api/patinetes/` — cadastra um patinete novo (`201 Created` ou `400` se tiver erro de validação)
- `GET /api/patinetes/{id}/` — busca um patinete específico (`200` ou `404`)
- `PUT /api/patinetes/{id}/` e `PATCH /api/patinetes/{id}/` — atualiza um patinete
- `DELETE /api/patinetes/{id}/` — apaga um patinete (`204 No Content`)
- `POST /api/patinetes/{id}/iniciar_corrida/` — inicia a corrida (`em_uso = True`). Retorna `409 Conflict` se já estiver em uso ou com bateria menor que 15%
- `GET /api/patinetes/resumo/` — mostra quantos patinetes estão em uso e a média de bateria deles

## Exemplos de uso

Criar patinete (`POST /api/patinetes/`):
```json
{
  "codigo": "PAT001",
  "modelo": "Xiaomi M365",
  "bateria_percentual": 80,
  "em_uso": false,
  "localizacao": "Centro",
  "total_km": "0.0"
}
```

Resposta do resumo (`GET /api/patinetes/resumo/`):
```json
{
  "quantidade_em_uso": 1,
  "media_bateria_em_uso": 80.0
}
```

## Testes

Para rodar os testes do Django:
```bash
python manage.py test patinetes
```

Também deixamos na raiz do repositório o arquivo `API Patinetes - Testes de Qualidade - Equipe 22.postman_collection.json` para importar e testar as rotas direto no Postman.