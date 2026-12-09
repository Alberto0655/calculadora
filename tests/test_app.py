import unittest
from app import app

class CalculadoraTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_inicio(self):
        r = self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["status"], "ok")

    def test_health(self):
        r = self.client.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), {"status": "healthy"})

    def test_suma(self):
        r = self.client.get("/api/calculadora?operacion=sumar&a=8&b=2")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["resultado"], 10)

    def test_resta(self):
        r = self.client.get("/api/calculadora?operacion=restar&a=8&b=2")
        self.assertEqual(r.get_json()["resultado"], 6)

    def test_multiplicacion(self):
        r = self.client.get("/api/calculadora?operacion=multiplicar&a=8&b=2")
        self.assertEqual(r.get_json()["resultado"], 16)

    def test_division(self):
        r = self.client.get("/api/calculadora?operacion=dividir&a=8&b=2")
        self.assertEqual(r.get_json()["resultado"], 4)

    def test_division_entre_cero(self):
        r = self.client.get("/api/calculadora?operacion=dividir&a=8&b=0")
        self.assertEqual(r.status_code, 400)

    def test_parametros_invalidos(self):
        r = self.client.get("/api/calculadora?operacion=sumar&a=abc&b=2")
        self.assertEqual(r.status_code, 400)

if __name__ == "__main__":
    unittest.main()
