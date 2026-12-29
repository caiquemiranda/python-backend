# App 14 - Notas com autenticação

API em FastAPI e interface em React para criar notas privadas ou públicas. Só quem criou a nota pode editá-la ou excluí-la.

## Como rodar

```bash
cd app14/backend
pip install -r requirements.txt
python main.py
```

A documentação da API abre em http://localhost:8000/docs. Em outro terminal, inicie a interface:

```bash
cd app14/frontend
npm install
npm start
```

## Configuração

Defina `SECRET_KEY` para assinar os tokens de login. Sem ela, a API cria uma chave temporária, e os logins expiram ao reiniciar.

## Testes

```bash
cd app14/backend
pip install pytest httpx==0.24.1
python -m pytest
```
