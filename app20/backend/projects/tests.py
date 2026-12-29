from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import Project, ProjectMembership


class ProjetosTest(APITestCase):
    def setUp(self):
        criar = get_user_model().objects.create_user
        self.ana, self.bia, self.caio = (criar(nome, f'{nome}@exemplo.com') for nome in ('ana', 'bia', 'caio'))

    def test_projeto_so_aparece_para_quem_participa(self):
        self.assertEqual(self.client.get('/api/projects/').status_code, 401)
        self.client.force_authenticate(self.ana)
        projeto = self.client.post('/api/projects/', {'name': 'Site novo'})
        self.assertEqual(projeto.status_code, 201, projeto.data)
        self.assertEqual(len(self.nomes()), 1)

        self.client.force_authenticate(self.bia)
        self.assertEqual(self.nomes(), [])

    def test_projetos_com_o_mesmo_nome_ganham_enderecos_diferentes(self):
        self.client.force_authenticate(self.ana)
        for _ in range(2):
            self.assertEqual(self.client.post('/api/projects/', {'name': 'Site'}).status_code, 201)
        self.assertEqual({p['slug'] for p in self.projetos()}, {'site', 'site-2'})

    def test_so_quem_administra_gerencia_membros(self):
        projeto = Project.objects.create(name='Site', owner=self.ana)
        ProjectMembership.objects.create(project=projeto, user=self.bia, role='member')
        endereco = f'/api/projects/{projeto.pk}/members/'
        novo = {'user_id': self.caio.pk, 'role': 'member'}

        self.client.force_authenticate(self.bia)
        self.assertEqual(self.client.get(endereco).status_code, 200)
        self.assertEqual(self.client.post(endereco, novo).status_code, 403)
        self.client.force_authenticate(self.ana)
        self.assertEqual(self.client.post(endereco, novo).status_code, 201)

    def nomes(self):
        return [p['name'] for p in self.projetos()]

    def projetos(self):
        dados = self.client.get('/api/projects/').data
        return dados['results'] if 'results' in dados else dados
