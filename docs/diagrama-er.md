## Diagrama Entidade-Relacionamento (ER)

```mermaid
erDiagram
    ABRIGO ||--o{ ANIMAL : abriga
    ANIMAL ||--o{ ADOCAO : possui
    ADOTANTE ||--o{ ADOCAO : realiza

    ABRIGO {
        int id PK
        varchar nome "max 100"
        varchar endereco "max 200"
        varchar telefone "max 15"
        int capacidade "PositiveInteger"
    }

    ANIMAL {
        int id PK
        int abrigo_id FK "PROTECT, opcional"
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
        int id PK
        varchar nome "max 120"
        varchar cpf UK "max 11"
        varchar telefone "max 15"
        boolean possui_outros_animais
    }

    ADOCAO {
        int id PK
        int animal_id FK "PROTECT"
        int adotante_id FK "PROTECT"
        datetime data_adocao "auto_now_add"
        varchar status "em_analise, aprovada, concluida, cancelada"
        boolean termo_assinado
        text observacoes "opcional"
    }
```

### Relacionamentos
* **Abrigo → Animal (1:N):** um abrigo pode abrigar vários animais (`on_delete=PROTECT`, `related_name='animais'`).
* **Animal → Adoção (1:N):** um animal pode estar vinculado a registros de adoção (`on_delete=PROTECT`, `related_name='adocoes'`).
* **Adotante → Adoção (1:N):** um adotante pode realizar várias adoções (`on_delete=PROTECT`, `related_name='adocoes'`).