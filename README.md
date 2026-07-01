# {{ENTREGA_NOME}}

Estrutura base para uma nova entrega.

## Pastas
- `input/`: arquivos de entrada
- `output/`: arquivos gerados
- `scripts/`: automacoes e scripts da entrega

## Como usar
1. Copie os arquivos necessarios para `input/`.
2. Edite `scripts/main.py` com a regra de negocio da entrega.
3. Rode o script com o Python da raiz do workspace:

```powershell
..\\..\\..\\.venv\\Scripts\\python.exe .\\scripts\\main.py
```

Se a entrega ficar independente e crescer, crie um `requirements.txt` especifico e, se necessario, uma `.venv` propria.