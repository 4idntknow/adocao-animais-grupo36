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
