import uuid

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app


@pytest.fixture
def api():
    """API com um banco em memória, novo a cada teste."""
    banco = create_engine('sqlite://', connect_args={'check_same_thread': False}, poolclass=StaticPool)
    Base.metadata.create_all(banco)
    sessao = sessionmaker(bind=banco)()
    app.dependency_overrides[get_db] = lambda: sessao
    yield TestClient(app)
    app.dependency_overrides.clear()
    sessao.close()


def entrar(api):
    nome = f'usuario{uuid.uuid4().hex[:8]}'
    dados = {'username': nome, 'email': f'{nome}@exemplo.com', 'password': 'senha12345'}
    assert api.post('/users/', json=dados).status_code == 201
    resposta = api.post('/token', data={'username': nome, 'password': 'senha12345'})
    assert resposta.status_code == 200
    return {'Authorization': f"Bearer {resposta.json()['access_token']}"}


def test_nota_privada_so_abre_para_o_dono(api):
    dono, outra_pessoa = entrar(api), entrar(api)
    nota = api.post('/notes/', json={'title': 'Privada', 'content': 'Texto'}, headers=dono)
    assert nota.status_code == 201
    endereco = f"/notes/{nota.json()['id']}"

    assert api.get(endereco, headers=dono).json()['title'] == 'Privada'
    assert api.get(endereco, headers=outra_pessoa).status_code == 403
    assert api.get(endereco).status_code == 401


def test_so_o_dono_edita_e_exclui(api):
    dono, outra_pessoa = entrar(api), entrar(api)
    nota = api.post('/notes/', json={'title': 'Nota', 'content': 'Texto', 'is_public': True}, headers=dono)
    endereco = f"/notes/{nota.json()['id']}"

    assert api.put(endereco, json={'title': 'Outro'}, headers=outra_pessoa).status_code == 403
    assert api.delete(endereco, headers=outra_pessoa).status_code == 403
    assert api.put(endereco, json={'title': 'Novo'}, headers=dono).json()['title'] == 'Novo'
    assert api.delete(endereco, headers=dono).status_code == 204
    assert api.get(endereco, headers=dono).status_code == 404


def test_senha_errada_nao_entra(api):
    entrar(api)
    assert api.post('/token', data={'username': 'ninguem', 'password': 'errada'}).status_code == 401
