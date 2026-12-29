# Backend em Python, do servidor HTTP ao Django

[![Testes](https://github.com/caiquemiranda/python-backend/actions/workflows/testes.yml/badge.svg)](https://github.com/caiquemiranda/python-backend/actions/workflows/testes.yml)

Vinte projetos independentes, em ordem de dificuldade: começam com Python puro, passam por Flask e FastAPI e terminam em APIs com Django REST Framework. Os projetos 11 a 19 também têm interface em React.

## Por onde começar

| Se você quer | Veja |
|---|---|
| Entender HTTP sem framework | [01](app01) e [02](app02) |
| Criar a primeira API | [03](app03) com Flask ou [08](app08) com FastAPI |
| Organizar uma API maior | [07](app07) com Blueprints ou [10](app10) em camadas |
| Implementar login | [05](app05) com sessão, [10](app10) e [14](app14) com JWT, [18](app18) com Django |
| Receber arquivos | [06](app06) com Flask ou [19](app19) com Django |
| Ligar React a uma API | [11](app11) e [12](app12), depois [13](app13) |
| Mostrar dados em gráficos | [15](app15) |
| Controlar permissões por projeto e papel | [20](app20) |

## Projetos

| # | Projeto | Tecnologias |
|---|---|---|
| [01](app01) | Servidor HTTP com rotas e páginas HTML | Python puro |
| [02](app02) | Gerenciador de tarefas salvo em JSON | Python puro |
| [03](app03) | API de catálogo de produtos | Flask |
| [04](app04) | Tarefas com página web e API | Flask, SQLite |
| [05](app05) | Cadastro, login e área protegida | Flask, SQLite |
| [06](app06) | Envio, download e exclusão de arquivos | Flask, SQLite |
| [07](app07) | API versionada em módulos | Flask, Blueprints |
| [08](app08) | API com validação e documentação automática | FastAPI, Pydantic |
| [09](app09) | API de tarefas com banco de dados | FastAPI, SQLAlchemy |
| [10](app10) | Usuários, papéis e itens com JWT | FastAPI, SQLAlchemy, JWT |
| [11](app11) | Primeira conversa entre interface e API | Flask, React |
| [12](app12) | Formulário com validação no servidor | FastAPI, React |
| [13](app13) | Gerenciador de tarefas completo | Flask, SQLAlchemy, React |
| [14](app14) | Notas privadas e públicas com login | FastAPI, JWT, React |
| [15](app15) | Painel de gráficos com dados fictícios | FastAPI, pandas, React, Recharts |
| [16](app16) | Primeira integração com Django | Django REST, React |
| [17](app17) | Tarefas e categorias com filtros | Django REST, React |
| [18](app18) | Cadastro, login e perfil | Django REST, JWT, React |
| [19](app19) | Envio de imagens e documentos | Django REST, React |
| [20](app20) | API de projetos, equipes, tarefas e horas | Django REST, JWT |

O repositório também tem a [API de clima](weather_api_project), que consulta o OpenWeatherMap.

## Como rodar

Use o Python 3.10, a versão dos testes automáticos. Os projetos com interface também precisam do Node.js.

**1. Crie o ambiente e instale as dependências** na pasta do projeto. Nos projetos 11 a 20, use a pasta `backend`. O 01 e o 02 não têm dependências.

```bash
cd app03
python -m venv venv
source venv/bin/activate   # no Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**2. Inicie a API:**

| Projetos | Comando | Endereço |
|---|---|---|
| 01 | `python simple_http_server.py` | http://localhost:8000 |
| 02 a 06 | `python app.py` | http://localhost:8000 |
| 07 | `python run.py` | http://localhost:5000/api/v1/products/ |
| 08 a 10, 12, 14 e 15 | `python main.py` | http://localhost:8000/docs |
| 11 e 13 | `python app.py` | http://localhost:5000 |
| 16 a 20 | `python manage.py migrate` e depois `python manage.py runserver` | http://localhost:8000 |

**3. Inicie a interface**, nos projetos 11 a 19, em outro terminal:

```bash
cd frontend
npm install
npm start
```

## Testes

A cada PR, o GitHub instala, inicia e consulta os 20 projetos. Os projetos 14 e 17 a 20 e a API de clima também têm testes de comportamento, como impedir que uma pessoa abra a nota de outra.

## Limites conhecidos

- São projetos de estudo. As configurações de desenvolvimento, como o modo de depuração, não servem para produção.
- A interface do app 20 está incompleta: há componentes, mas falta a configuração para iniciá-la. A API funciona sozinha.
- As interfaces em React não têm testes automáticos.

## Licença

[MIT](LICENSE)
