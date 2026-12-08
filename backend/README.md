# Backend

## Requisitos
- Python 3.11 ou superior.

## Executar localmente
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`. Documentação interativa em `/docs`; verificação de saúde em `/health`.

## Testes
```bash
pip install -r requirements.txt
PYTHONPATH=. pytest
```
