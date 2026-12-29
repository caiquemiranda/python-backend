from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

SENHA = 'Uma-senha-forte-1'


class ContasTest(APITestCase):
    def setUp(self):
        self.ana = get_user_model().objects.create_user('ana', 'ana@exemplo.com', SENHA)
        self.bia = get_user_model().objects.create_user('bia', 'bia@exemplo.com', SENHA)

    def test_login_e_perfil(self):
        self.assertEqual(self.client.post('/api/users/token/', {'username': 'ana', 'password': 'x'}).status_code, 401)
        login = self.client.post('/api/users/token/', {'username': 'ana', 'password': SENHA})
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")
        self.assertEqual(self.client.get('/api/users/me/').data['username'], 'ana')

    def test_atualiza_o_proprio_perfil(self):
        self.client.force_authenticate(self.bia)
        self.assertEqual(self.client.put('/api/users/update_profile/', {'first_name': 'Bia'}).status_code, 200)
        self.bia.refresh_from_db()
        self.assertEqual(self.bia.first_name, 'Bia')

    def test_ninguem_altera_a_conta_de_outra_pessoa(self):
        self.client.force_authenticate(self.bia)
        endereco = f'/api/users/{self.ana.pk}/'
        self.assertEqual(self.client.patch(endereco, {'first_name': 'X'}).status_code, 403)
        self.assertEqual(self.client.delete(endereco).status_code, 403)
