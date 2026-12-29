from rest_framework.test import APITestCase

SENHA = 'Uma-senha-forte-1'


class UsuariosTest(APITestCase):
    def cadastrar(self, **mudancas):
        dados = {'email': 'ana@exemplo.com', 'password': SENHA, 'password2': SENHA,
                 'first_name': 'Ana', 'last_name': 'Lima', **mudancas}
        return self.client.post('/api/users/register/', dados)

    def test_cadastro_login_e_perfil(self):
        self.assertEqual(self.cadastrar().status_code, 201)
        login = self.client.post('/api/token/', {'email': 'ana@exemplo.com', 'password': SENHA})
        self.assertEqual(login.status_code, 200, login.data)

        self.assertEqual(self.client.get('/api/users/profile/').status_code, 401)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")
        self.assertEqual(self.client.get('/api/users/profile/').data['email'], 'ana@exemplo.com')

    def test_recusa_senhas_diferentes_e_email_repetido(self):
        self.assertEqual(self.cadastrar(password2='outra').status_code, 400)
        self.assertEqual(self.cadastrar().status_code, 201)
        self.assertEqual(self.cadastrar().status_code, 400)
