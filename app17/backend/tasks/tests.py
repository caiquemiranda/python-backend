from rest_framework.test import APITestCase


class TarefasTest(APITestCase):
    def test_cria_filtra_e_conclui(self):
        categoria = self.client.post('/api/categories/', {'name': 'Estudos'})
        self.assertEqual(categoria.status_code, 201, categoria.data)
        tarefa = self.client.post('/api/tasks/', {'title': 'Ler', 'category': categoria.data['id']})
        self.assertEqual(tarefa.status_code, 201, tarefa.data)
        self.assertEqual(tarefa.data['category_name'], 'Estudos')

        endereco = f"/api/tasks/{tarefa.data['id']}/"
        self.assertEqual(self.client.patch(endereco, {'title': 'Reler'}).data['title'], 'Reler')
        self.assertEqual(self.client.delete(endereco).status_code, 204)
        self.assertEqual(self.client.get(endereco).status_code, 404)
