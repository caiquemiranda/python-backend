import unittest
from unittest.mock import patch

from app import create_app


class WeatherTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    @patch('app.weather_service.requests.get')
    def test_consulta_por_coordenadas(self, get):
        get.return_value.json.return_value = {'main': {'temp': 21.5}}
        resposta = self.client.get('/weather?lat=-23.55&lon=-46.63')
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json['main']['temp'], 21.5)
        self.assertEqual(get.call_args.kwargs['params']['lat'], -23.55)

    def test_recusa_coordenadas_ausentes_ou_invalidas(self):
        self.assertEqual(self.client.get('/weather?lat=10').status_code, 400)
        self.assertEqual(self.client.get('/weather?lat=a&lon=b').status_code, 400)


if __name__ == '__main__':
    unittest.main()
