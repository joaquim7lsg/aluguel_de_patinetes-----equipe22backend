# Aluguel de Patinetes - Equipe 22

Projeto back-end feito em Python com Django e Django REST Framework para gerenciar o aluguel de patinetes elétricos.

## Equipe

- **Eduane Silva da Conceição** - Documentação (README.md) e organização do repositório
- **Joaquim Lourenço** - Liderança, integração do repositório e revisão geral
- **Rômulo Marinho Mendes** - Views, filtros, ação iniciar_corrida e rota resumo
- **Marlyson Sousa Pereira** - Model, serializers, migrations e Django Admin
- **Naira Vitória Rosa Costa** - Testes, coleção no Postman e relatório de qualidade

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

- `codigo`: texto único (padronizado em maiúsculo e sem espaços extras)
- `modelo`: modelo do patinete
- `bateria_percentual`: inteiro de 0 a 100 (padrão 100)
- `em_uso`: booleano (`False` por padrão)
- `localizacao`: localização atual do patinete
- `total_km`: quilometragem rodada (padrão 0)
- `data_cadastro`: preenchida automaticamente

## Endpoints da API

| Método | Endpoint | Descrição | Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/patinetes/` | Lista os patinetes (filtros: `?em_uso=` e `?bateria_minima=`) | `200 OK` |
| `POST` | `/api/patinetes/` | Cadastra um patinete novo | `201 Created` / `400` |
| `GET` | `/api/patinetes/{id}/` | Busca um patinete pelo `id` | `200 OK` / `404` |
| `PUT` | `/api/patinetes/{id}/` | Atualiza todos os campos do patinete | `200 OK` / `400` / `404` |
| `PATCH` | `/api/patinetes/{id}/` | Atualiza parcialmente o patinete | `200 OK` / `400` / `404` |
| `DELETE` | `/api/patinetes/{id}/` | Remove um patinete | `204 No Content` / `404` |
| `POST` | `/api/patinetes/{id}/iniciar_corrida/` | Inicia corrida (`em_uso = True`) se livre e bateria `>= 15%` | `200 OK` / `409 Conflict` |
| `GET` | `/api/patinetes/resumo/` | Retorna total em uso e média de bateria dos que estão em uso | `200 OK` |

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

O relatório de qualidade e a pasta `Evidências-testes` também estão disponíveis no repositório para consulta e validação das rotas. 