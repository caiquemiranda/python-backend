from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from projects.models import Project


class TarefasTest(APITestCase):
    def setUp(self):
        criar = get_user_model().objects.create_user
        self.ana, self.bia = (criar(nome, f'{nome}@exemplo.com') for nome in ('ana', 'bia'))
        self.projeto = Project.objects.create(name='Site', owner=self.ana)
        self.client.force_authenticate(self.ana)

    def criar_tarefa(self):
        return self.client.post('/api/tasks/tasks/', {'title': 'Menu', 'project': self.projeto.pk})

    def test_cria_abre_e_edita(self):
        self.assertEqual(self.criar_tarefa().status_code, 201)
        endereco = f'/api/tasks/tasks/{self.projeto.tasks.get().pk}/'
        self.assertEqual(self.client.get(endereco).data['title'], 'Menu')
        self.assertEqual(self.client.patch(endereco, {'description': 'No topo'}).data['description'], 'No topo')

    def test_comentario_e_horas_ficam_com_quem_registrou(self):
        self.criar_tarefa()
        tarefa = self.projeto.tasks.get().pk
        comentario = self.client.post('/api/tasks/comments/', {'task': tarefa, 'content': 'Feito'})
        self.assertEqual(comentario.data['author']['username'], 'ana', comentario.data)
        horas = self.client.post('/api/tasks/time-entries/', {'task': tarefa, 'hours': '1.5', 'date': '2026-01-10'})
        self.assertEqual(horas.data['user']['username'], 'ana', horas.data)

    def test_quem_esta_fora_nao_usa_o_projeto(self):
        self.criar_tarefa()
        tarefa = self.projeto.tasks.get().pk
        self.client.force_authenticate(self.bia)
        self.assertEqual(self.criar_tarefa().status_code, 400)
        self.assertEqual(self.client.get(f'/api/tasks/tasks/{tarefa}/').status_code, 404)
        self.assertEqual(self.client.post('/api/tasks/comments/', {'task': tarefa, 'content': 'Oi'}).status_code, 400)
