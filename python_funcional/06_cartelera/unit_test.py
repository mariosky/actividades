import unittest


class Test(unittest.TestCase):
    def test_minimos(self):
        """Incluye una película que alcanza exactamente los dos mínimos."""
        acepta = crear_criterio(2020, 80)
        self.assertTrue(callable(acepta))
        self.assertIs(acepta(("Sur", 2020, 80)), True)
        self.assertIs(acepta(("Luz", 2022, 90)), True)

    def test_rechazos(self):
        """Exige tanto el año mínimo como el puntaje mínimo."""
        acepta = crear_criterio(2020, 80)
        self.assertTrue(callable(acepta))
        self.assertIs(acepta(("Mar", 2024, 79)), False)
        self.assertIs(acepta(("Luz", 2019, 95)), False)
        self.assertIs(acepta(("Sol", 2019, 79)), False)

    def test_criterios_independientes(self):
        """Al alternar criterios se conservan ambos pares de límites."""
        ciclo = crear_criterio(2020, 80)
        estrenos = crear_criterio(2025, 0)
        self.assertTrue(callable(ciclo) and callable(estrenos))
        self.assertIs(ciclo(("Sur", 2020, 80)), True)
        self.assertIs(estrenos(("Sur", 2020, 80)), False)
        self.assertIs(estrenos(("Sol", 2025, 0)), True)
        self.assertIs(ciclo(("Sol", 2025, 0)), False)

    def test_orden_estable(self):
        """Ordena por puntaje descendente y respeta empates y duplicados."""
        cartelera = crear_cartelera(lambda p: True, lambda p: p[0])
        self.assertTrue(callable(cartelera))
        datos = [("Sur", 2020, 80), ("Mar", 2024, 95), ("Luz", 2025, 80)]
        datos.append(datos[0])
        self.assertEqual(cartelera(datos), ["Mar", "Sur", "Luz", "Sur"])

    def test_predicado_libre(self):
        """Admite otro predicado y un formato de salida elegido por el usuario."""
        cartelera = crear_cartelera(lambda p: p[0][0] == "S", lambda p: (p[1], p[0]))
        self.assertTrue(callable(cartelera))
        datos = [("Sol", 2025, 0), ("Mar", 2024, 95), ("Sur", 2020, 80)]
        self.assertEqual(cartelera(datos), [(2020, "Sur"), (2025, "Sol")])

    def test_presentacion(self):
        """Presenta solo las películas admitidas y en el orden final."""
        visitas = []

        def presentar(p):
            visitas.append(p[0])
            return p[2]

        cartelera = crear_cartelera(lambda p: p[1] >= 2024, presentar)
        self.assertTrue(callable(cartelera))
        datos = [("Sol", 2025, 0), ("Sur", 2020, 80), ("Mar", 2024, 95)]
        self.assertEqual(cartelera(datos), [95, 0])
        self.assertEqual(visitas, ["Mar", "Sol"])

    def test_sin_resultados(self):
        """Entrega una lista vacía sin películas o sin coincidencias."""
        cartelera = crear_cartelera(lambda p: False, lambda p: p[0])
        self.assertTrue(callable(cartelera))
        self.assertEqual(cartelera([]), [])
        self.assertEqual(cartelera([("Sur", 2020, 80)]), [])

    def test_reutilizacion(self):
        """La misma cartelera procesa catálogos sucesivos sin acumular datos."""
        cartelera = crear_cartelera(lambda p: True, lambda p: p[0])
        self.assertTrue(callable(cartelera))
        primera = cartelera([("Sol", 2025, 0)])
        segunda = cartelera([("Norte", 2021, 87)])
        self.assertEqual(primera, ["Sol"])
        self.assertEqual(segunda, ["Norte"])
        self.assertEqual(cartelera([]), [])

    def test_pureza(self):
        """Conserva el catálogo y devuelve listas independientes al repetir la consulta."""
        cartelera = crear_cartelera(lambda p: p[2] >= 80, lambda p: p)
        self.assertTrue(callable(cartelera))
        datos = [("Sol", 2025, 0), ("Sur", 2020, 80), ("Mar", 2024, 95)]
        original = datos.copy()
        resultado = cartelera(datos)
        self.assertEqual(resultado, [original[2], original[1]])
        self.assertEqual(datos, original)
        repeticion = cartelera(datos)
        self.assertIsNot(resultado, repeticion)
        self.assertEqual(resultado, repeticion)
        self.assertEqual(datos, original)

    def test_integracion(self):
        """Combina las dos fábricas y mantiene independientes dos carteleras."""
        titulos = crear_cartelera(crear_criterio(2020, 80), lambda p: p[0])
        fichas = crear_cartelera(crear_criterio(2025, 0), lambda p: (p[0], p[2]))
        self.assertTrue(callable(titulos) and callable(fichas))
        datos = [("Sur", 2020, 80), ("Sol", 2025, 0), ("Luz", 2025, 80)]
        self.assertEqual(titulos(datos), ["Sur", "Luz"])
        self.assertEqual(fichas(datos), [("Luz", 80), ("Sol", 0)])
        self.assertEqual(titulos(datos), ["Sur", "Luz"])
