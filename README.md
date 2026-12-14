# Adoção de Animais - Grupo 36

API REST em Django e Django REST Framework para divulgar animais de abrigos e registrar adoções. Na Entrega 2, o banco passou de SQLite para **MySQL em Docker** e o projeto ganhou três entidades relacionadas ao `Animal`: `Abrigo`, `Adotante` e `Adocao`.

## Integrantes

- Enzo Pietro Silva Santos (4idntknow)
- Pedro Asafe Soares Monteiro (pedro-asafe)
- Kauã Rick Marques Cutrim (kauarick23)
- Carlos Augusto Castro Holanda (NeXaSC)

## Descrição do problema

Os abrigos precisam divulgar os animais disponíveis para adoção e manter essas informações atualizadas. A API permite cadastrar, consultar, alterar e remover animais, filtrá-los por espécie, porte, status e abrigo, e registrar adoções. Cada animal pode pertencer a um abrigo, e cada adoção liga um animal a um adotante. O banco impede apagar um abrigo, um animal ou um adotante que ainda esteja em uso.

## Instalação e execução

Requisitos: Git, Python 3.12 e Docker com Docker Compose. Não instale o MySQL na máquina: ele roda só no container.

```bash
git clone https://github.com/4idntknow/adocao-animais-grupo36.git
cd adocao-animais-grupo36
cp .env.example .env        # troque as senhas (use as mesmas nos dois blocos)
docker compose up -d
docker compose ps           # espere o estado ficar healthy
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

No Windows (PowerShell):

```powershell
Copy-Item .env.example .env
py -m venv venv
venv\Scripts\Activate.ps1
```

No Linux, o `mysqlclient` precisa de bibliotecas de compilação:

```bash
sudo apt install python3-dev default-libmysqlclient-dev build-essential pkg-config
```

A API fica em `http://127.0.0.1:8000/api/` e o admin em `http://127.0.0.1:8000/admin/`.

### Variáveis de ambiente (`.env`)

O `.env.example` está no repositório, sem senhas reais. O `.env` fica só na sua máquina e está no `.gitignore`.

| Bloco | Variáveis | Quem lê |
|---|---|---|
| MySQL | `MYSQL_ROOT_PASSWORD`, `MYSQL_DATABASE`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_PORT` | `docker-compose.yml` |
| Django | `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | `config/settings.py` |

Usuário, senha e porta precisam ser iguais nos dois blocos. A aplicação usa o usuário `desafio_user`, nunca o `root`.

### Versão do MySQL

O enunciado cita o MySQL 8.0, mas o `docker-compose.yml` usa `mysql:8.4` (versão LTS). O motivo: o Django 6.1.3 do projeto exige MySQL 8.4 ou superior. Com a imagem 8.0, o `migrate` falha com `NotSupportedError: MySQL 8.4 or later is required`.

### Comandos úteis do Docker

| Comando | O que faz |
|---|---|
| `docker compose up -d` | sobe o banco em segundo plano |
| `docker compose ps` | mostra o estado (esperar `healthy`) |
| `docker compose logs -f db` | acompanha o log do MySQL |
| `docker compose stop` / `docker compose start` | desliga e religa sem perder dados |
| `docker compose down` | remove o container e mantém os dados no volume `mysql_data` |
| `docker compose down -v` | remove também o volume (apaga o banco) |

Se aparecer `port is already allocated`, mude `MYSQL_PORT` e `DB_PORT` no `.env` para o mesmo valor (por exemplo, `3307`). Se aparecer conflito do nome `mysql-desafio`, rode `docker compose down` na pasta do outro clone.

### Backup e restauração (mysqldump)

```bash
# backup
docker compose exec -T db sh -c 'mysqldump --no-tablespaces -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' > backup.sql

# restauração
docker compose exec -T db sh -c 'mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" "$MYSQL_DATABASE"' < backup.sql
```

## Diagrama ER

```mermaid
erDiagram
    ABRIGO |o--o{ ANIMAL : abriga
    ANIMAL ||--o{ ADOCAO : possui
    ADOTANTE ||--o{ ADOCAO : realiza

    ABRIGO {
        bigint id PK
        varchar nome "max 100"
        varchar endereco "max 200"
        varchar telefone "max 20"
        int capacidade "PositiveInteger"
    }

    ANIMAL {
        bigint id PK
        bigint abrigo_id FK "PROTECT, opcional"
        varchar nome "max 100"
        varchar especie "max 100"
        varchar porte "pequeno, medio, grande"
        int idade_meses
        boolean castrado
        varchar status "disponivel, em_processo, adotado"
        text descricao "max 1000, opcional"
        datetime criado_em "auto_now_add"
    }

    ADOTANTE {
        bigint id PK
        varchar nome "max 120"
        varchar cpf UK "11 digitos"
        varchar telefone "max 15"
        boolean possui_outros_animais
    }

    ADOCAO {
        bigint id PK
        bigint animal_id FK "PROTECT"
        bigint adotante_id FK "PROTECT"
        datetime data_adocao "auto_now_add"
        varchar status "em_analise, aprovada, concluida, cancelada"
        boolean termo_assinado
        text observacoes "opcional"
    }
```

## Entidades

| Entidade | Campos | Único | Ordenação (`Meta.ordering`) |
|---|---|---|---|
| **Animal** | `nome`, `especie`, `porte`, `idade_meses`, `castrado`, `status`, `descricao`, `abrigo` (FK, opcional), `criado_em` | nome + espécie (validação no serializer, sem diferenciar maiúsculas) | `-criado_em` |
| **Abrigo** | `nome`, `endereco`, `telefone`, `capacidade` | — | `nome` |
| **Adotante** | `nome`, `cpf`, `telefone`, `possui_outros_animais` | `cpf` (`unique=True`) | `nome` |
| **Adocao** | `animal` (FK), `adotante` (FK), `data_adocao`, `status`, `termo_assinado`, `observacoes` | — | `-data_adocao` |

Todos os models têm `__str__`. O `status` do Animal aceita `disponivel`, `em_processo` e `adotado`. O `status` da Adocao aceita `em_analise`, `aprovada`, `concluida` e `cancelada`.

### Relacionamentos e `on_delete`

| Relação | Tipo | `on_delete` | `related_name` | Motivo |
|---|---|---|---|---|
| Animal → Abrigo | N:1, opcional (`null=True`, `blank=True`) | `PROTECT` | `animais` | Não se apaga um abrigo que ainda tem animais cadastrados. O campo é opcional para o animal poder existir sem abrigo e para os testes da Entrega 1 continuarem válidos. |
| Adocao → Animal | N:1 | `PROTECT` | `adocoes` | O histórico de adoções não pode perder o animal. |
| Adocao → Adotante | N:1 | `PROTECT` | `adocoes` | O histórico de adoções não pode perder o adotante. |

`CASCADE` apagaria animais ou adoções junto com o registro pai, e `SET_NULL` deixaria adoções sem animal ou sem adotante. Por isso as três relações usam `PROTECT`. Quando a exclusão é bloqueada, a API devolve **409** com mensagem clara, e não 500.

## Endpoints

| Verbo | Rota | Descrição | Status |
|---|---|---|---|
| GET | /api/animais/ | Lista os animais (paginada) | 200 |
| POST | /api/animais/ | Cadastra um animal | 201, 400 |
| GET | /api/animais/{id}/ | Mostra um animal | 200, 404 |
| PUT | /api/animais/{id}/ | Substitui um animal | 200, 400, 404 |
| PATCH | /api/animais/{id}/ | Altera parte dos dados | 200, 400, 404 |
| DELETE | /api/animais/{id}/ | Remove um animal | 204, 404, 409 |
| POST | /api/animais/{id}/adotar/ | Marca o animal como adotado | 200, 404, 409 |
| GET | /api/animais/resumo/ | Mostra o total e as contagens | 200 |
| GET | /api/abrigos/ | Lista os abrigos (paginada) | 200 |
| POST | /api/abrigos/ | Cadastra um abrigo | 201, 400 |
| GET | /api/abrigos/{id}/ | Mostra um abrigo | 200, 404 |
| PUT | /api/abrigos/{id}/ | Substitui um abrigo | 200, 400, 404 |
| PATCH | /api/abrigos/{id}/ | Altera parte dos dados | 200, 400, 404 |
| DELETE | /api/abrigos/{id}/ | Remove um abrigo | 204, 404, 409 |
| GET | /api/adotantes/ | Lista os adotantes (paginada) | 200 |
| POST | /api/adotantes/ | Cadastra um adotante | 201, 400 |
| GET | /api/adotantes/{id}/ | Mostra um adotante | 200, 404 |
| PUT | /api/adotantes/{id}/ | Substitui um adotante | 200, 400, 404 |
| PATCH | /api/adotantes/{id}/ | Altera parte dos dados | 200, 400, 404 |
| DELETE | /api/adotantes/{id}/ | Remove um adotante | 204, 404, 409 |
| GET | /api/adocoes/ | Lista as adoções (paginada) | 200 |
| POST | /api/adocoes/ | Registra uma adoção | 201, 400 |
| GET | /api/adocoes/{id}/ | Mostra uma adoção | 200, 404 |
| PUT | /api/adocoes/{id}/ | Substitui uma adoção | 200, 400, 404 |
| PATCH | /api/adocoes/{id}/ | Altera parte dos dados | 200, 400, 404 |
| DELETE | /api/adocoes/{id}/ | Remove uma adoção | 204, 404 |

Verbos não permitidos em uma rota retornam 405.

Parâmetros das listagens:

| Rota | Filtros e busca |
|---|---|
| `/api/animais/` | `?especie=`, `?porte=`, `?status=`, `?abrigo=`, `?search=`, `?ordering=`, `?page=` |
| `/api/abrigos/` | `?capacidade=`, `?search=`, `?ordering=`, `?page=` |
| `/api/adotantes/` | `?possui_outros_animais=`, `?search=`, `?ordering=`, `?page=` |
| `/api/adocoes/` | `?status=`, `?adotante=`, `?animal=`, `?termo_assinado=`, `?search=`, `?ordering=`, `?page=` |

### Regras de negócio

- **Animal:** o nome precisa ter pelo menos 2 caracteres; a idade em meses não pode ser negativa; não pode haver outro animal com o mesmo nome e espécie; o `abrigo`, quando enviado, precisa existir (id inexistente devolve 400).
- **Adotante:** o CPF precisa ter 11 dígitos numéricos e não pode repetir.
- **Adocao:** não é possível registrar adoção de um animal que já está `adotado` (400). Ao criar uma adoção com status `aprovada` ou `concluida`, o animal passa a `adotado`.
- **Exclusão protegida:** apagar um abrigo com animais, um adotante com adoções ou um animal com adoções devolve **409**.

## Exemplos de requisição e resposta

Os exemplos usam os campos reais dos serializers. Os ids e datas mudam conforme os dados do seu banco.

### GET /api/animais/

Requisição:

```http
GET /api/animais/?abrigo=1
```

Resposta `200 OK`:

```json
{
    "count": 2,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "nome": "Rex",
            "especie": "cachorro",
            "porte": "medio",
            "idade_meses": 24,
            "castrado": true,
            "status": "disponivel",
            "descricao": "Animal para testes.",
            "abrigo": 1,
            "criado_em": "2026-12-11T20:09:36.936076-03:00"
        },
        {
            "id": 2,
            "nome": "Luna",
            "especie": "gato",
            "porte": "pequeno",
            "idade_meses": 12,
            "castrado": true,
            "status": "disponivel",
            "descricao": "Gatinha para teste.",
            "abrigo": 1,
            "criado_em": "2026-12-11T20:15:02.118001-03:00"
        }
    ]
}
```

### POST /api/animais/

Requisição (com a chave estrangeira `abrigo`):

```json
{
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 36,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal associado ao abrigo.",
    "abrigo": 1
}
```

Resposta `201 Created`:

```json
{
    "id": 3,
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 36,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal associado ao abrigo.",
    "abrigo": 1,
    "criado_em": "2026-12-11T20:20:41.402113-03:00"
}
```

Requisição com abrigo inexistente (`"abrigo": 999999`). Resposta `400 Bad Request`:

```json
{
    "abrigo": [
        "Pk inválido \"999999\" - objeto não existe."
    ]
}
```

Requisição com `status` fora das opções (`"status": "asd"`). Resposta `400 Bad Request`:

```json
{
    "status": [
        "\"asd\" não é uma escolha válida."
    ]
}
```

Requisição com nome e espécie já cadastrados. Resposta `400 Bad Request`:

```json
{
    "non_field_errors": [
        "Animal já existe na base de dados."
    ]
}
```

### GET /api/animais/{id}/

Requisição:

```http
GET /api/animais/3/
```

Resposta `200 OK`:

```json
{
    "id": 3,
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 36,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal associado ao abrigo.",
    "abrigo": 1,
    "criado_em": "2026-12-11T20:20:41.402113-03:00"
}
```

Resposta `404 Not Found` (id inexistente):

```json
{
    "detail": "No Animal matches the given query."
}
```

### PUT /api/animais/{id}/

Requisição (todos os campos):

```json
{
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 40,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal atualizado pelo PUT.",
    "abrigo": 1
}
```

Resposta `200 OK`:

```json
{
    "id": 3,
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 40,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal atualizado pelo PUT.",
    "abrigo": 1,
    "criado_em": "2026-12-11T20:20:41.402113-03:00"
}
```

Requisição sem o campo `nome`. Resposta `400 Bad Request`:

```json
{
    "nome": [
        "Este campo é obrigatório."
    ]
}
```

### PATCH /api/animais/{id}/

Requisição (só o que muda):

```json
{
    "descricao": "Thor teve sua descricao atualizada pelo PATCH."
}
```

Resposta `200 OK`:

```json
{
    "id": 3,
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 40,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Thor teve sua descricao atualizada pelo PATCH.",
    "abrigo": 1,
    "criado_em": "2026-12-11T20:20:41.402113-03:00"
}
```

### DELETE /api/animais/{id}/

Requisição:

```http
DELETE /api/animais/3/
```

Resposta `204 No Content` (sem corpo).

Se o animal tiver adoção registrada, a resposta é `409 Conflict`:

```json
{
    "erro": "Não é possível excluir, existem registros vinculados."
}
```

### POST /api/animais/{id}/adotar/

Requisição:

```http
POST /api/animais/3/adotar/
```

Resposta `200 OK`:

```json
{
    "id": 3,
    "nome": "Thor",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 40,
    "castrado": true,
    "status": "adotado",
    "descricao": "Thor teve sua descricao atualizada pelo PATCH.",
    "abrigo": 1,
    "criado_em": "2026-12-11T20:20:41.402113-03:00"
}
```

Resposta `409 Conflict` (animal já adotado):

```json
{
    "erro": "Animal não pode ser adotado."
}
```

### GET /api/animais/resumo/

Requisição:

```http
GET /api/animais/resumo/
```

Resposta `200 OK`:

```json
{
    "total": 4,
    "por_status": [
        { "status": "adotado", "total": 1 },
        { "status": "disponivel", "total": 3 }
    ],
    "por_especie": [
        { "especie": "Pitbull", "total": 1 },
        { "especie": "cachorro", "total": 3 }
    ],
    "por_porte": [
        { "porte": "grande", "total": 1 },
        { "porte": "medio", "total": 3 }
    ]
}
```

### Abrigos

`POST /api/abrigos/`

Requisição:

```json
{
    "nome": "Abrigo Esperança",
    "endereco": "Rua das Flores, 100",
    "telefone": "98999999999",
    "capacidade": 50
}
```

Resposta `201 Created`:

```json
{
    "id": 1,
    "nome": "Abrigo Esperança",
    "endereco": "Rua das Flores, 100",
    "telefone": "98999999999",
    "capacidade": 50
}
```

`GET /api/abrigos/` devolve a lista paginada no mesmo formato de `count`, `next`, `previous` e `results`. `GET /api/abrigos/1/`, `PUT` e `PATCH` seguem o mesmo padrão dos animais, com o corpo acima.

`DELETE /api/abrigos/1/` com animais vinculados. Resposta `409 Conflict`:

```json
{
    "erro": "Abrigo em uso: ainda há animais vinculados a ele."
}
```

`DELETE` de um abrigo sem animais devolve `204 No Content`.

### Adotantes

`POST /api/adotantes/`

Requisição:

```json
{
    "nome": "Maria Silva",
    "cpf": "12345678901",
    "telefone": "98999999999",
    "possui_outros_animais": false
}
```

Resposta `201 Created`:

```json
{
    "id": 1,
    "nome": "Maria Silva",
    "cpf": "12345678901",
    "telefone": "98999999999",
    "possui_outros_animais": false
}
```

Requisição com CPF já cadastrado. Resposta `400 Bad Request`:

```json
{
    "cpf": [
        "adotante com este cpf já existe."
    ]
}
```

Requisição com CPF de menos de 11 dígitos. Resposta `400 Bad Request`:

```json
{
    "cpf": [
        "CPF deve ter 11 dígitos."
    ]
}
```

`DELETE /api/adotantes/1/` com adoções vinculadas. Resposta `409 Conflict`:

```json
{
    "erro": "Adotante em uso: existem adoções vinculadas a ele."
}
```

### Adoções

`POST /api/adocoes/`

Requisição:

```json
{
    "animal": 3,
    "adotante": 1,
    "status": "aprovada",
    "termo_assinado": true,
    "observacoes": "Teste de adocao aprovada."
}
```

Resposta `201 Created` (o animal passa a `adotado`):

```json
{
    "id": 1,
    "animal": 3,
    "adotante": 1,
    "data_adocao": "2026-12-11T23:07:47.847452-03:00",
    "status": "aprovada",
    "termo_assinado": true,
    "observacoes": "Teste de adocao aprovada."
}
```

Requisição para um animal que já está `adotado`. Resposta `400 Bad Request`:

```json
{
    "non_field_errors": [
        "Animal já adotado."
    ]
}
```

Requisição com `"animal": 999999` (ou `"adotante": 999999`). Resposta `400 Bad Request`:

```json
{
    "animal": [
        "Pk inválido \"999999\" - objeto não existe."
    ]
}
```

### Verbo não permitido

Requisição:

```http
PUT /api/animais/
```

Resposta `405 Method Not Allowed`:

```json
{
    "detail": "Método \"PUT\" não permitido."
}
```

## Testes

```bash
python manage.py test
```

São 52 testes automatizados: os 21 da Entrega 1, ajustados aos novos relacionamentos, e 31 novos para Abrigo, Adotante, Adocao, chave estrangeira inexistente, filtro por abrigo, CPF inválido e duplicado, exclusões protegidas (409) e regras das adoções.

Outras verificações:

```bash
python manage.py check
python manage.py makemigrations --check   # esperado: No changes detected
```

## Coleção e prints

- Coleção do Postman da Entrega 2: [postman/](postman). Importe o JSON e configure a variável `base_url` com `http://127.0.0.1:8000/api`.
- Coleção da Entrega 1: [colecao/](colecao).
- Evidências dos testes e das requisições: [prints/entrega2/](prints/entrega2).

### DBeaver

Conexão MySQL com host `127.0.0.1`, porta `3306`, banco `desafio_db` e o usuário `desafio_user`.

Prints da conexão, das tabelas criadas e do diagrama ER ("View Diagram"): [dbprints/](dbprints).