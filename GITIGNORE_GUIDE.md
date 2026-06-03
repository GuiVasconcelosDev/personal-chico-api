# Guia: Como usar .gitignore para manter repositório limpo

## O que é .gitignore?

O `.gitignore` é um arquivo que diz ao Git quais arquivos e diretórios devem ser **ignorados** e não fazer commit no repositório. Isso é essencial para manter apenas os arquivos essenciais do projeto.

## Por que usar .gitignore?

### ❌ Problemas de não usar .gitignore:
- Repositório fica muito grande e lento
- Expõe informações sensíveis (senhas, chaves API)
- Polui o histórico com arquivos temporários
- Causa conflitos ao trabalhar em equipe

### ✅ Benefícios:
- Repositório limpo e rápido
- Apenas código fonte é versionado
- Segurança: dados sensíveis não são expostos
- Facilita colaboração entre desenvolvedores

## Arquivos que DEVE fazer commit

```
✅ Código fonte (.py, .js, etc)
✅ requirements.txt ou package.json
✅ .gitignore
✅ README.md
✅ Configurações (settings.py, mas sem dados sensíveis)
✅ Templates, CSS, imagens estáticas
✅ Testes
✅ Documentação
✅ Scripts de migration
```

## Arquivos que NÃO deve fazer commit

```
❌ Ambiente virtual (venv/, neutro/, env/)
❌ Banco de dados (*.sqlite3, *.db)
❌ Arquivos compilados (__pycache__, *.pyc)
❌ .env (dados sensíveis)
❌ node_modules/ (para projetos com Node)
❌ Cache (__pycache__, .pytest_cache/)
❌ Logs (*.log)
❌ Configurações de IDE (.vscode/, .idea/)
❌ Arquivos temporários (*~, *.tmp, *.bak)
❌ .DS_Store (arquivos do macOS)
```

## Como funciona o .gitignore neste projeto

Este projeto já contém um `.gitignore` pré-configurado. Vamos entender as seções:

### 1. **Ambiente Virtual**
```gitignore
neutro/
venv/
env/
ENV/
.venv
```
Ignora diretórios de ambiente virtual. Cada desenvolvedor cria o seu localmente.

### 2. **Banco de Dados**
```gitignore
*.sqlite3
*.sqlite
*.db
```
Ignora bancos de dados. Cada desenvolvedor tem seu próprio DB local.

### 3. **Python compilado**
```gitignore
__pycache__/
*.py[cod]
*$py.class
*.so
```
Arquivos compilados são regenerados automaticamente.

### 4. **Testes e Cobertura**
```gitignore
.coverage
.pytest_cache/
htmlcov/
```
Resultados de testes são temporários.

### 5. **IDEs e Editores**
```gitignore
.vscode/
.idea/
*.swp
.DS_Store
```
Configurações pessoais de cada desenvolvedor.

### 6. **Variáveis de Ambiente**
```gitignore
.env
.env.local
.env.*.local
```
⚠️ CRÍTICO: Nunca fazer commit de .env com dados sensíveis!

## Exemplo prático

### Estrutura do projeto:
```
personal-chico-api/
├── neutro/                  ← Será ignorado (venv)
├── db.sqlite3               ← Será ignorado (banco de dados)
├── __pycache__/             ← Será ignorado (cache Python)
├── .vscode/                 ← Será ignorado (IDE)
├── .env                     ← Será ignorado (sensível)
├── .gitignore               ← ✅ Será commitado
├── README.md                ← ✅ Será commitado
├── requirements.txt         ← ✅ Será commitado
├── manage.py                ← ✅ Será commitado
├── core/                    ← ✅ Será commitado
├── accounts/                ← ✅ Será commitado
└── journal/                 ← ✅ Será commitado
```

## Como configurar seu repositório

### 1. **Inicializar Git (primeira vez)**
```bash
git init
git add .
git commit -m "Commit inicial com .gitignore"
git remote add origin https://github.com/seu-usuario/personal-chico-api.git
git push -u origin main
```

### 2. **Verificar quais arquivos serão commitados**
```bash
# Ver arquivos que serão adicionados
git status

# Ver apenas arquivos rastreados
git ls-files

# Ver arquivos ignorados
git status --ignored
```

### 3. **Adicionar apenas arquivos necessários**
```bash
# Adicionar tudo (respeita .gitignore)
git add .

# Ou adicionar arquivos específicos
git add README.md requirements.txt
git add accounts/ journal/ core/
```

### 4. **Fazer commit e push**
```bash
git commit -m "Descrição das alterações"
git push origin main
```

## Boas práticas

### ✅ DO's (Faça)

1. **Sempre fazer commit do requirements.txt**
   ```bash
   pip freeze > requirements.txt
   git add requirements.txt
   ```

2. **Criar arquivo .env.example**
   ```bash
   # .env.example (exemplo sem valores sensíveis)
   DEBUG=True
   SECRET_KEY=seu_secret_key_aqui
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

3. **Documentar como configurar o projeto**
   - Incluir instruções no README
   - Explicar como criar o .env

4. **Revisar antes de fazer commit**
   ```bash
   git diff          # Ver mudanças
   git status        # Ver arquivos não rastreados
   ```

### ❌ DON'Ts (Não faça)

1. **Não fazer commit do banco de dados**
   ```bash
   ❌ git add db.sqlite3
   ```

2. **Não fazer commit do ambiente virtual**
   ```bash
   ❌ git add neutro/
   ❌ git add venv/
   ```

3. **Não fazer commit de .env com dados sensíveis**
   ```bash
   ❌ git add .env
   # O .gitignore deve impedir isso automaticamente
   ```

4. **Não fazer commit de arquivos compilados**
   ```bash
   ❌ git add __pycache__/
   ❌ git add *.pyc
   ```

## Corrigindo erros (removendo arquivos já commitados)

Se você acidentalmente fez commit de um arquivo que deveria ser ignorado:

### 1. **Remover do histórico (opção mais limpa)**
```bash
# Remove o arquivo do Git (mas mantém localmente)
git rm --cached db.sqlite3

# Ou para um diretório inteiro
git rm --cached -r neutro/

# Fazer commit da remoção
git commit -m "Remove arquivos que deveriam estar no .gitignore"
git push
```

### 2. **Limpar histórico completo (nuclear option)**
```bash
# Aviso: Isso reescreve o histórico!
git filter-branch --tree-filter 'rm -f db.sqlite3' HEAD
```

## Exemplo real do nosso projeto

```bash
# 1. Criar ambiente virtual
python3.12 -m venv neutro
source neutro/bin/activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Aplicar migrations (cria db.sqlite3 localmente)
python manage.py migrate

# 4. Verificar o que vai ser commitado
git status

# Saída esperada:
# On branch main
# Changes not staged for commit:
#   ...
# Untracked files:
#   (nenhum - tudo está no .gitignore!)

# 5. Fazer commit
git add .
git commit -m "Implementar funcionalidades"
git push
```

## Verificando se o .gitignore está funcionando

```bash
# Ver arquivos que estão sendo ignorados
git check-ignore -v neutro/bin/activate
git check-ignore -v db.sqlite3
git check-ignore -v __pycache__

# Ver todos os arquivos ignorados recursivamente
git ls-files --others --ignored --exclude-standard
```

## Estrutura ideal de commit para este projeto

```
Arquivos que devem estar no repositório:
.gitignore              ✅
README.md               ✅
requirements.txt        ✅
.env.example            ✅
manage.py               ✅
core/
  settings.py           ✅
  urls.py               ✅
  wsgi.py               ✅
  asgi.py               ✅
accounts/
  models.py             ✅
  views.py              ✅
  serializers.py        ✅
  urls.py               ✅
  permissions.py        ✅
journal/
  models.py             ✅
  views.py              ✅
  serializers.py        ✅
  urls.py               ✅
  permissions.py        ✅
  management/           ✅
    commands/           ✅
      create_editor_group.py ✅

Arquivos que NÃO devem estar no repositório:
neutro/                 ❌ (criado localmente)
db.sqlite3              ❌ (criado localmente)
.env                    ❌ (dados sensíveis)
__pycache__/            ❌ (gerado automaticamente)
*.pyc                   ❌ (gerado automaticamente)
.vscode/                ❌ (preferências pessoais)
.idea/                  ❌ (preferências pessoais)
```

## Dicas finais

1. **Sempre revisar antes de fazer push**
   ```bash
   git diff origin/main
   ```

2. **Usar branches para desenvolvimento**
   ```bash
   git checkout -b feature/nova-funcionalidade
   ```

3. **Fazer commits frequentes com mensagens claras**
   ```bash
   git commit -m "Adicionar endpoint de logout"
   ```

4. **Nunca fazer force push em repositório compartilhado**
   ```bash
   ❌ git push -f origin main
   ```

5. **Manter .gitignore atualizado**
   - Se adicionar nova tecnologia (Node, etc), atualize o .gitignore
   - Exemplo: `npm install` cria `node_modules/` (ignorado)

---

**Agora seu repositório ficará limpo, seguro e profissional!** 🚀
