import unittest

from parameterized import parameterized

from validador import validar_password, MENSAJES


class Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("Se ejecuta al principio de todo")


    def setUp(self):
        print("Se ejecuta justo antes de cada test")

    @parameterized.expand([
        ("123", MENSAJES["LEN"]),
        ("1234ABCD-", MENSAJES["UPPER"]),
        ("1234abcd-", MENSAJES["LOWER"]),
        ("1234abCD1", MENSAJES["SIMBOLOS"]),
        ("1234abCD-", MENSAJES["OK"]),
    ])
    def test_validar_password(self, password, res):
        mensaje = validar_password(password)
        self.assertEqual(mensaje, res)

    def tearDown(self):
        print("Se ejecuta justo después de cada test")


    @classmethod
    def tearDownClass(cls):
        print("Se ejecuta al final de todo")


if __name__ == '__main__':
    unittest.main()