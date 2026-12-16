import unittest


class Test(unittest.TestCase):
    def test_cambio_positivo(self):
        """Suma el cambio a un puntaje dentro de la escala."""
        self.assertEqual(ajustar_puntaje(71, 4), 75)

    def test_cambio_negativo(self):
        """Resta puntos sin perder un resultado positivo."""
        self.assertEqual(ajustar_puntaje(80, -12), 68)

    def test_limite_superior(self):
        """Acota en 100 incluso un aumento muy grande."""
        self.assertEqual(ajustar_puntaje(98, 500), 100)

    def test_limite_inferior(self):
        """Acota en cero un puntaje que quedaría negativo."""
        self.assertEqual(ajustar_puntaje(3, -10), 0)

    def test_extremos(self):
        """Acepta ambos límites y conserva un puntaje sin cambio."""
        self.assertEqual(ajustar_puntaje(0, 0), 0)
        self.assertEqual(ajustar_puntaje(99, 1), 100)
        self.assertEqual(ajustar_puntaje(80, 0), 80)
        self.assertIs(type(ajustar_puntaje(80, 0)), int)

    def test_catalogo_vacio(self):
        """Devuelve una lista vacía cuando no hay películas."""
        self.assertEqual(ajustar_catalogo([], 5), [])

    def test_orden_y_duplicados(self):
        """Mantiene títulos, años, orden y repeticiones al ajustar."""
        datos = [("Sur", 2013, 3), ("Luz", 2025, 98), ("Sur", 2013, 3)]
        esperado = [("Sur", 2013, 8), ("Luz", 2025, 100), ("Sur", 2013, 8)]
        self.assertEqual(ajustar_catalogo(datos, 5), esperado)

    def test_independencia(self):
        """Cada corrección parte de los puntajes originales."""
        datos = [("Luz", 2025, 98), ("Sur", 2013, 3)]
        original = datos.copy()
        esperado = [("Luz", 2025, 94), ("Sur", 2013, 0)]
        self.assertEqual(ajustar_catalogo(datos, -4), esperado)
        self.assertEqual(datos, original)
        self.assertEqual(ajustar_catalogo(datos, -4), esperado)
        self.assertEqual(datos, original)

    def test_lista_nueva(self):
        """Crea otra lista incluso cuando el cambio es cero."""
        datos = [("Norte", 2020, 45)]
        salida = ajustar_catalogo(datos, 0)
        self.assertEqual(salida, [("Norte", 2020, 45)])
        self.assertEqual(datos, [("Norte", 2020, 45)])
        self.assertIsNot(salida, datos)
