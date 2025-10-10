import unittest

from pycparser.plyparser import parameterized

from validador import validar_password, MENSAJES


class Tests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("Se ejecuta al principio de todo")


    def setUp(self):
        print("Se ejecuta justo antes de cada test")

    def test_password_sin_mayus(self):
        password = "1234abcd-"
        error = validar_password(password)
        self.assertEqual(error, MENSAJES["LOWER"])

    def test_password_sin_minus(self):
        password = "1234ABCD-"
        error = validar_password(password)
        self.assertEqual(error, MENSAJES["UPPER"])

    def test_password_len_8(self):
        password = "123"
        error = validar_password(password)
        self.assertEqual(error, MENSAJES["LEN"])

    def test_password_con_simbolo(self):
        password = "1234ABcd1"
        error = validar_password(password)
        self.assertEqual(error, MENSAJES["SIMBOLOS"])

    def test_password_valida(self):
        password = "1234ABcd_"
        res = validar_password(password)
        self.assertEqual(res, MENSAJES["OK"])

    def tearDown(self):
        print("Se ejecuta justo después de cada test")


    @classmethod
    def tearDownClass(cls):
        print("Se ejecuta al final de todo")


if __name__ == '__main__':
    unittest.main()