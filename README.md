# Aluguel de Patinetes — Equipe 22 (Back-end)

DESAFIO TRILHAS BACK-END — Desenvolvimento de um sistema de aluguel de patinetes elétricos espalhados pela cidade utilizando Python 3 com Django e Django REST Framework.

## Integrantes — Equipe 22

| Integrante | Papel no Projeto |
| :--- | :--- |
| Eduane Silva da Conceição | Documentação (`README.md`) e Organização |
| Joaquim Lourenço | Liderança, Integração do Repositório e Revisão Geral |
| Rômulo Marinho Mendes | Desenvolvimento da API (`views.py`, filtros, ação `iniciar_corrida` e rota `resumo`) |
| Marlyson Sousa Pereira | Modelagem de Dados, Serializers, Migrations e Painel `/admin/` |
| Naira Vitória Rosa Costa | Qualidade e Testes Automatizados / API (Thunder Client / Postman / Insomnia) |

---

## Tecnologias Utilizadas

* Python 3
* Django (`6.1.3` no `requirements.text`)
* Django REST Framework
* SQLite (banco de dados padrão de desenvolvimento)

---

## Estrutura do Projeto

```text
aluguel_de_patinetes-------equipe22backend/
└── aluguelpatinetes/
    ├── config/              # Configurações do projeto Django e rotas principais (/admin/ e /api/)
    ├── patinetes/           # App principal (models, serializers, views, urls, admin, tests, migrations)
    ├── manage.py            # Utilitário de linha de comando do Django
    ├── README.md            # Documentação do projeto
    └── requirements.text    # Dependências registradas no projeto
```

---

## Como Instalar e Rodar o Projeto

### 1. Clonar o repositório
```bash
git clone [https://github.com/joaquin71sg/aluguel_de_patinetes-------equipe22backend.git](https://github.com/joaquin71sg/aluguel_de_patinetes-------equipe22backend.git)
cd aluguel_de_patinetes-------equipe22backend/aluguelpatinetes
```

### 2. Criar e ativar o ambiente virtual (`venv`)

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
pip install django djangorestframework
```
*(Observação: o arquivo de dependências no repositório está nomeado como `requirements.text`.)*

### 4. Aplicar as migrações do banco de dados
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. (Opcional) Criar superusuário para acessar o painel `/admin/`
```bash
python manage.py createsuperuser
```

### 6. Iniciar o servidor de desenvolvimento
```bash
python manage.py runserver
```

* API: `http://127.0.0.1:8000/api/patinetes/`
* Painel administrativo: `http://127.0.0.1:8000/admin/`

---

## Campos do Modelo `Patinete`

| Campo | Tipo / Configuração no Código | Observações |
| :--- | :--- | :--- |
| `id` | Gerado automaticamente | Somente leitura no serializer |
| `codigo` | `CharField(max_length=20, unique=True)` | Padronizado em maiúsculo e sem espaços extras na validação; não permite duplicidade |
| `modelo` | `CharField(max_length=100)` | Ex.: `"Xiaomi M365"` |
| `bateria_percentual` | `IntegerField(default=100)` | Padrão `100`; validado para ficar entre `0` e `100` |
| `em_uso` | `BooleanField(default=False)` | Padrão `False` (disponível) |
| `localizacao` | `CharField(max_length=200)` | Ex.: `"Centro"` |
| `total_km` | `DecimalField(max_digits=8, decimal_places=1, default=0)` | Padrão `0` |
| `data_cadastro` | `DateTimeField(auto_now_add=True)` | Preenchido automaticamente na criação; somente leitura no serializer |

---

## Endpoints da API

| Método HTTP | Endpoint | Descrição | Status de Retorno |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/patinetes/` | Lista os patinetes cadastrados (com suporte a filtros) | `200 OK` |
| `POST` | `/api/patinetes/` | Cadastra um novo patinete | `201 Created` / `400 Bad Request` |
| `GET` | `/api/patinetes/{id}/` | Detalha um patinete pelo `id` | `200 OK` / `404 Not Found` |
| `PUT` | `/api/patinetes/{id}/` | Atualiza todos os campos de um patinete | `200 OK` / `400 Bad Request` / `404 Not Found` |
| `PATCH` | `/api/patinetes/{id}/` | Atualiza parcialmente os campos de um patinete | `200 OK` / `400 Bad Request` / `404 Not Found` |
| `DELETE` | `/api/patinetes/{id}/` | Remove um patinete | `204 No Content` / `404 Not Found` |
| `GET` ou `POST` | `/api/patinetes/{id}/iniciar_corrida/` | Marca `em_uso = True` se disponível e com bateria `>= 15%` | `200 OK` / `409 Conflict` / `404 Not Found` |
| `GET` | `/api/patinetes/resumo/` | Retorna quantidade de patinetes em uso e média de bateria dos que estão em uso | `200 OK` |

### Filtros disponíveis em `GET /api/patinetes/`
* `em_uso`: aceita `true` / `1` ou `false` / `0` (ex.: `/api/patinetes/?em_uso=false`).
* `bateria_minima`: número inteiro (ex.: `/api/patinetes/?bateria_minima=50`).

---

## Exemplos de Requisição e Resposta (JSON)

### 1. Criar Patinete (`POST /api/patinetes/`)

**Requisição:**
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

**Resposta (`201 Created`):**
```json
{
  "id": 1,
  "codigo": "PAT001",
  "modelo": "Xiaomi M365",
  "bateria_percentual": 80,
  "em_uso": false,
  "localizacao": "Centro",
  "total_km": "0.0",
  "data_cadastro": "2026-12-02T21:40:00-03:00"
}
```

### 2. Iniciar Corrida (`POST /api/patinetes/1/iniciar_corrida/`)

**Resposta de Sucesso (`200 OK`):**
```json
{
  "id": 1,
  "codigo": "PAT001",
  "modelo": "Xiaomi M365",
  "bateria_percentual": 80,
  "em_uso": true,
  "localizacao": "Centro",
  "total_km": "0.0",
  "data_cadastro": "2026-12-02T21:40:00-03:00"
}
```

**Resposta de Conflito — Já em uso (`409 Conflict`):**
```json
{
  "detail": "O patinete ja está em uso."
}
```

**Resposta de Conflito — Bateria abaixo de 15% (`409 Conflict`):**
```json
{
  "detail": "Bateria insuficiente para iniciar a corrida (mínimo de 15%)."
}
```

### 3. Resumo da Frota (`GET /api/patinetes/resumo/`)

**Resposta (`200 OK`):**
```json
{
  "quantidade_em_uso": 1,
  "media_bateria_em_uso": 80.0
}
```

### 4. Erros de Validação (`400 Bad Request`)

**Bateria menor que 0 ou maior que 100:**
```json
{
  "bateria_percentual": [
    "O percentual da bateria deve estar entre 0 e 100."
  ]
}
```

**Código duplicado:**
```json
{
  "codigo": [
    "Já existe um patinete com este código."
  ]
}
```

---

## Testes Automatizados

Para rodar os testes existentes no app `patinetes`:

```bash
python manage.py test patinetes
```