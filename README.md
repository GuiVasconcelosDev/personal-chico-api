# Personal Chico API

API REST desenvolvida com Django e Django REST Framework para gerenciar um diário pessoal (Journal) com autenticação JWT e controle de permissões.

## Funcionalidades

- ✅ Autenticação com JWT (JSON Web Tokens)
- ✅ Registro de usuários
- ✅ Endpoint `/api/me/` para visualizar dados do usuário logado
- ✅ Logout com invalidação de tokens (token blacklist)
- ✅ Entradas de diário com diferentes moods (Feliz, Neutro, Triste)
- ✅ Entradas públicas e privadas
- ✅ Grupo "Editor" com permissões de leitura em todas as entradas
- ✅ Controle de permissões por ownership e grupos

## Requisitos

- Python 3.12+
- Django 6.0.6
- Django REST Framework 3.17.1
- djangorestframework-simplejwt 5.5.1
- pip/virtualenv

## Instalação

### 1. Clonar o repositório

```bash
git clone <seu-repositorio>
cd personal-chico-api
```

### 2. Criar e ativar ambiente virtual

```bash
# Linux/Mac
python3.12 -m venv neutro
source neutro/bin/activate

# Windows
python -m venv neutro
neutro\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Aplicar migrations

```bash
python manage.py migrate
```

### 5. Criar o grupo "Editor"

```bash
python manage.py create_editor_group
```

### 6. Criar superuser (opcional, para acessar admin)

```bash
python manage.py createsuperuser
```

### 7. Executar servidor

```bash
python manage.py runserver
```

O servidor estará disponível em `http://localhost:8000`

## Endpoints Disponíveis

### Autenticação

#### POST `/api/auth/login/`
Obtém access e refresh tokens

**Request:**
```json
{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

**Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### POST `/api/auth/register/`
Registra um novo usuário

**Request:**
```json
{
  "username": "novo_usuario",
  "email": "email@example.com",
  "password": "senha_segura_123"
}
```

#### POST `/api/auth/refresh/`
Renova o access token usando o refresh token

**Request:**
```json
{
  "refresh": "seu_refresh_token"
}
```

#### POST `/api/auth/logout/`
Invalida o refresh token (requer autenticação)

**Headers:**
```
Authorization: Bearer seu_access_token
```

**Request:**
```json
{
  "refresh": "seu_refresh_token"
}
```

### Usuário

#### GET `/api/auth/me/`
Retorna dados do usuário autenticado

**Headers:**
```
Authorization: Bearer seu_access_token
```

**Response:**
```json
{
  "id": 1,
  "username": "seu_usuario",
  "email": "email@example.com",
  "date_joined": "2026-06-03T10:30:00Z"
}
```

### Entradas de Diário (Journal)

#### GET `/api/entries/`
Lista as entradas do usuário autenticado (ou todas se for Editor)

**Headers:**
```
Authorization: Bearer seu_access_token
```

**Response:**
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "author": "seu_usuario",
      "title": "Meu primeiro dia",
      "content": "Hoje foi um ótimo dia...",
      "mood": "happy",
      "is_public": false,
      "created_at": "2026-06-03T10:30:00Z"
    }
  ]
}
```

#### POST `/api/entries/`
Cria uma nova entrada (requer autenticação)

**Headers:**
```
Authorization: Bearer seu_access_token
```

**Request:**
```json
{
  "title": "Meu dia",
  "content": "Descrição completa...",
  "mood": "happy",
  "is_public": true
}
```

#### GET `/api/entries/{id}/`
Retorna uma entrada específica (se for seu dono ou você for Editor)

**Headers:**
```
Authorization: Bearer seu_access_token
```

#### PUT `/api/entries/{id}/`
Atualiza uma entrada (apenas o owner pode)

**Headers:**
```
Authorization: Bearer seu_access_token
```

**Request:**
```json
{
  "title": "Título atualizado",
  "content": "Conteúdo atualizado...",
  "mood": "neutral",
  "is_public": false
}
```

#### DELETE `/api/entries/{id}/`
Deleta uma entrada (apenas o owner pode)

**Headers:**
```
Authorization: Bearer seu_access_token
```

#### GET `/api/entries/public/`
Lista todas as entradas marcadas como públicas (sem autenticação)

**Response:**
```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "author": "usuario1",
      "title": "Uma entrada pública",
      "content": "Este conteúdo é público...",
      "mood": "happy",
      "created_at": "2026-06-03T10:30:00Z"
    }
  ]
}
```

## Opções de Mood

- `happy` - Feliz
- `neutral` - Neutro
- `sad` - Triste

## Permissões e Grupos

### Owner (Dono da entrada)
- ✅ Ver suas próprias entradas
- ✅ Criar entradas
- ✅ Editar suas entradas
- ✅ Deletar suas entradas

### Editor (Membro do grupo "Editor")
- ✅ Ver todas as entradas
- ❌ Editar entradas alheias
- ❌ Deletar entradas alheias

### Usuário comum
- ✅ Ver suas próprias entradas
- ✅ Criar entradas
- ✅ Editar suas entradas
- ✅ Deletar suas entradas

### Público
- ✅ Ver entradas marcadas como públicas (sem login)

## Como adicionar um usuário ao grupo "Editor"

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import Group, User

editor_group = Group.objects.get(name='Editor')
user = User.objects.get(username='seu_usuario')
user.groups.add(editor_group)
```

## Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto (opcional):

```env
DEBUG=True
SECRET_KEY=sua_chave_secreta
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

## Estrutura do Projeto

```
personal-chico-api/
├── accounts/              # App de autenticação e usuários
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── permissions.py
├── journal/               # App de entradas de diário
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   ├── permissions.py
│   └── management/
│       └── commands/
│           └── create_editor_group.py
├── core/                  # Configurações principais
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── manage.py
├── db.sqlite3             # Banco de dados (não fazer commit)
├── requirements.txt       # Dependências do projeto
└── .gitignore            # Arquivos para ignorar no git
```

## Exemplos de Uso

### 1. Registrar um novo usuário

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao",
    "email": "joao@example.com",
    "password": "senha123456"
  }'
```

### 2. Fazer login

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "joao",
    "password": "senha123456"
  }'
```

Copie o `access` token retornado.

### 3. Visualizar dados do usuário logado

```bash
curl -X GET http://localhost:8000/api/auth/me/ \
  -H "Authorization: Bearer seu_access_token"
```

### 4. Criar uma entrada de diário

```bash
curl -X POST http://localhost:8000/api/entries/ \
  -H "Authorization: Bearer seu_access_token" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Meu primeiro dia",
    "content": "Hoje foi um ótimo dia de aprendizado!",
    "mood": "happy",
    "is_public": true
  }'
```

### 5. Listar suas entradas

```bash
curl -X GET http://localhost:8000/api/entries/ \
  -H "Authorization: Bearer seu_access_token"
```

### 6. Ver entradas públicas (sem autenticação)

```bash
curl -X GET http://localhost:8000/api/entries/public/
```

### 7. Fazer logout

```bash
curl -X POST http://localhost:8000/api/auth/logout/ \
  -H "Authorization: Bearer seu_access_token" \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "seu_refresh_token"
  }'
```

## Desenvolvimento

### Criar migrations

```bash
python manage.py makemigrations
```

### Aplicar migrations

```bash
python manage.py migrate
```

### Executar testes

```bash
python manage.py test
```

### Acessar admin

Vá para `http://localhost:8000/admin/` com as credenciais do superuser.

## Troubleshooting

### "ModuleNotFoundError: No module named 'django'"
Certifique-se de que o ambiente virtual está ativado:
```bash
source neutro/bin/activate  # Linux/Mac
neutro\Scripts\activate      # Windows
```

### Porta 8000 já está em uso
Use outra porta:
```bash
python manage.py runserver 8001
```

### Erro de autenticação em qualquer endpoint
Verifique se o token JWT está no header:
```
Authorization: Bearer seu_token_aqui
```

## Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e pull requests.

## Licença

Este projeto está sob a licença MIT.

## Autor

Desenvolvido como projeto educacional de Django REST Framework.
