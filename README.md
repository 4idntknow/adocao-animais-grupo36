# Adoção de Animais - Grupo 36

## Integrantes
- Pietro (4idntknow)
- Pedro Asafe (pedro-asafe)
- Kauã Rick (kauarick23)
- Carlos Augusto (NeXaSC)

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
COLE AQUI
```

Resposta `201 Created`:
```json
COLE AQUI
```

Resposta `400 Bad Request` (dados inválidos):
```json
COLE AQUI
```

---

### GET /api/animais/{id}/

Requisição:
```http
GET /api/animais/1/
```

Resposta `200 OK`:
```json
COLE AQUI
```

Resposta `404 Not Found`:
```json
COLE AQUI
```

---

### PUT /api/animais/{id}/

Requisição:
```json
COLE AQUI
```

Resposta `200 OK`:
```json
COLE AQUI
```

Resposta `400 Bad Request` (corpo incompleto):
```json
COLE AQUI
```

---

### PATCH /api/animais/{id}/

Requisição:
```json
COLE AQUI
```

Resposta `200 OK`:
```json
COLE AQUI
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
POST /api/animais/1/adotar/
```

Resposta `200 OK`:
```json
COLE AQUI
```

Resposta `409 Conflict` (animal já adotado):
```json
COLE AQUI
```

---

### GET /api/animais/resumo/

Requisição:
```http
GET /api/animais/resumo/
```

Resposta `200 OK`:
```json
COLE AQUI
```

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
