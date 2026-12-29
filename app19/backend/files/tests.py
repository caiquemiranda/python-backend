import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from rest_framework.test import APITestCase


class ArquivosTest(APITestCase):
    def test_envia_lista_e_exclui(self):
        with tempfile.TemporaryDirectory() as pasta, override_settings(MEDIA_ROOT=pasta):
            arquivo = SimpleUploadedFile('nota.txt', b'conteudo de teste', content_type='text/plain')
            envio = self.client.post('/api/files/', {'title': 'Nota', 'file': arquivo}, format='multipart')
            self.assertEqual(envio.status_code, 201, envio.data)
            self.assertEqual(envio.data['size'], 17)
            self.assertTrue(envio.data['is_document'])

            endereco = f"/api/files/{envio.data['id']}/"
            self.assertEqual(self.client.get(endereco).data['title'], 'Nota')
            self.assertEqual(self.client.delete(endereco).status_code, 204)
