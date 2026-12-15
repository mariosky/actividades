class Test(unittest.TestCase):
    def test_resumen_puntajes_basico(self):
        """Devuelve la tupla (minimo, maximo, promedio) correctamente"""
        res = resumen_puntajes([80, 90, 100])
        self.assertIsInstance(res, tuple)
        self.assertEqual(res, (80, 100, 90.0))

    def test_resumen_puntajes_redondeo(self):
        """Redondea el promedio a dos decimales"""
        self.assertEqual(resumen_puntajes([1, 2, 2]), (1, 2, 1.67))

    def test_intercambiar_extremos_lista_y_tupla(self):
        """Intercambia el primero y el último y devuelve una tupla nueva"""
        original = [10, 20, 30, 40]
        res = intercambiar_extremos(original)
        self.assertIsInstance(res, tuple)
        self.assertEqual(res, (40, 20, 30, 10))
        self.assertEqual(original, [10, 20, 30, 40])
        self.assertEqual(intercambiar_extremos(("a", "b")), ("b", "a"))

    def test_intercambiar_extremos_casos_borde(self):
        """Maneja secuencias vacías o de un solo elemento devolviendo tupla"""
        self.assertEqual(intercambiar_extremos([99]), (99,))
        self.assertEqual(intercambiar_extremos([]), ())

    def test_distancia_manhattan_positivas(self):
        """Calcula correctamente la distancia Manhattan con coordenadas positivas"""
        self.assertEqual(distancia_manhattan((1, 2), (4, 6)), 7)

    def test_distancia_manhattan_negativas_y_cero(self):
        """Calcula correctamente la distancia Manhattan con negativos y puntos iguales"""
        self.assertEqual(distancia_manhattan((-2, 3), (2, -1)), 8)
        self.assertEqual(distancia_manhattan((5, 5), (5, 5)), 0)
