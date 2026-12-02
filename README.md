# Adoção de Animais - Grupo 36

## Integrantes
- Enzo Pietro Silva Santos (4idntknow)
- Pedro Asafe Soares Monteiro (pedro-asafe)
- Kauã Rick Marques Cutrim (kauarick23)
- Carlos Augusto Castro Holanda (NeXaSC)

## Descrição do problema

Com o problema de que: os abrigos precisam divulgar os animais disponíveis para adoção e manter essas informações atualizadas, a API permite cadastrar, consultar, alterar e remover animais. Também permite filtrá-los por espécie, porte e status e registrar uma adoção.

## Endpoints

| Verbo | Rota | Descrição | Status |
|---|---|---|---|
| GET | /api/animais/ | Lista os animais (paginada) | 200 |
| POST | /api/animais/ | Cadastra um animal | 201, 400 |
| GET | /api/animais/{id}/ | Mostra um animal | 200, 404 |
| PUT | /api/animais/{id}/ | Substitui um animal | 200, 400, 404 |
| PATCH | /api/animais/{id}/ | Altera parte dos dados | 200, 400, 404 |
| DELETE | /api/animais/{id}/ | Remove um animal | 204, 404 |
| POST | /api/animais/{id}/adotar/ | Registra a adoção | 200, 404, 409 |
| GET | /api/animais/resumo/ | Mostra o total e as contagens | 200 |

Verbos não permitidos em uma rota retornam 405.

Parâmetros da listagem: `?especie=`, `?porte=`, `?status=`, `?search=`, `?ordering=` e `?page=`.

## Um exemplo de requisição e resposta (JSON) para cada verbo:

### GET /api/animais/

Requisição:
```http
GET /api/animais/
```

Resposta `200 OK`:
```json
{
    "count": 3,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "nome": "Rex",
            "especie": "cachorro",
            "porte": "medio",
            "idade_meses": 12,
            "castrado": true,
            "status": "disponivel",
            "descricao": "Animal docil",
            "criado_em": "2026-12-01T12:13:20.662108-03:00"
        },
        {
            "id": 2,
            "nome": "arthur",
            "especie": "Pitbull",
            "porte": "grande",
            "idade_meses": 12,
            "castrado": true,
            "status": "disponivel",
            "descricao": "auau",
            "criado_em": "2026-12-01T12:13:57.924607-03:00"
        },
        {
            "id": 4,
            "nome": "Rex",
            "especie": "cachorro",
            "porte": "medio",
            "idade_meses": 12,
            "castrado": true,
            "status": "disponivel",
            "descricao": "Animal docil",
            "criado_em": "2026-12-02T00:29:27.118001-03:00"
        }
    ]
}
```

---

### POST /api/animais/

Requisição:
```json
{{base_url}}/animais/  criar com dados válidos```

Resposta `201 Created`:
```json
{
    "id": 5,
    "nome": "Amora",
    "especie": "cachorro",
    "porte": "medio",
    "idade_meses": 10,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal para teste de paginacao.",
    "criado_em": "2026-12-02T13:23:20.647171-03:00"
}
```

Resposta `400 Bad Request` (dados inválidos):
```json
{
    "nome": "Amora",
    "especie": "123",
    "porte": "medio",
    "idade_meses": 111110,
    "castrado": true,
    "status": "asd",
    "descricao": "Animal para teste de paginacao."

{
    "status": [
        "\"asd\" não é uma escolha válida."
    ]
}
```

---

### GET /api/animais/{id}/

Requisição:
```http
GET /api/animais/2/
```

Resposta `200 OK`:
```json
{
    "id": 2,
    "nome": "arthur",
    "especie": "Pitbull",
    "porte": "grande",
    "idade_meses": 12,
    "castrado": true,
    "status": "disponivel",
    "descricao": "auau",
    "criado_em": "2026-12-01T12:13:57.924607-03:00"
}
```

Resposta `404 Not Found`:
```json
{
    "detail": "No Animal matches the given query."
}
```

---

### PUT /api/animais/{id}/

Requisição:
```json
{{base_url}}/animais/{{animal_id}}/
```

Resposta `200 OK`:
```json
{
    "id": 1,
    "nome": "Rex Atualizado",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 30,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Animal atualizado pelo PUT.",
    "criado_em": "2026-12-01T12:13:20.662108-03:00"
}
```

Resposta `400 Bad Request` (corpo incompleto):
```json
{
    "nome": [
        "Este campo é obrigatório."
    ]
}
```

---

### PATCH /api/animais/{id}/

Requisição:
```json
{{base_url}}/animais/{{animal_id}}/
```

Resposta `200 OK`:
```json
{
    "id": 1,
    "nome": "Rex Atualizado",
    "especie": "cachorro",
    "porte": "grande",
    "idade_meses": 30,
    "castrado": true,
    "status": "disponivel",
    "descricao": "Rex teve sua descricao atualizada pelo PATCH.",
    "criado_em": "2026-12-01T12:13:20.662108-03:00"
}
```

---

### DELETE /api/animais/{id}/

Requisição:
```http
DELETE /api/animais/1/
```

Resposta `204 No Content` (sem corpo).

---

### POST /api/animais/{id}/adotar/

Requisição:
```http
{{base_url}}/animais/{{animal_id}}/adotar/
```

Resposta `200 OK`:
```json
{
    "id": 4,
    "nome": "Rex",
    "especie": "cachorro",
    "porte": "medio",
    "idade_meses": 12,
    "castrado": true,
    "status": "adotado",
    "descricao": "Animal docil",
    "criado_em": "2026-12-02T00:29:27.118001-03:00"
}
```

Resposta `409 Conflict` (animal já adotado):
```json
{
    "erro": "Animal não pode ser adotado."
}
```

---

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
        {
            "status": "adotado",
            "total": 1
        },
        {
            "status": "disponivel",
            "total": 3
        }
    ],
    "por_especie": [
        {
            "especie": "Pitbull",
            "total": 1
        },
        {
            "especie": "cachorro",
            "total": 3
        }
    ],
    "por_porte": [
        {
            "porte": "grande",
            "total": 1
        },
        {
            "porte": "medio",
            "total": 3
        }
    ]
}
```
## Coleção e prints:

[COLEÇÃO](colecao)

[PRINTS](prints)

## Instalação e execução

Git e Python 3.12.

```bash
git clone https://github.com/4idntknow/adocao-animais-grupo36.git
cd adocao-animais-grupo36
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

No Windows (PowerShell):

```powershell
py -m venv venv
venv\Scripts\Activate.ps1
```

A API usa o prefixo `http://127.0.0.1:8000/api/`.
