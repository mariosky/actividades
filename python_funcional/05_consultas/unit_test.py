import unittest


class Test(unittest.TestCase):
    def test_seleccion_por_anio(self):
        """Aplica el criterio de año y devuelve las tuplas completas."""
        datos = [("Sur", 2023, 90), ("Luz", 2025, 80), ("Mar", 2024, 0)]
        original = datos.copy()
        revisadas = []

        def reciente(p):
            revisadas.append(p)
            return p[1] > 2023

        self.assertEqual(seleccionar(datos, reciente), original[1:])
        self.assertCountEqual(revisadas, original)
        self.assertEqual(datos, original)

    def test_predicado_distinto(self):
        """Acepta un criterio de título y conserva los duplicados."""
        datos = [("Sur", 2023, 90), ("Mar", 2024, 0), ("Sur", 2023, 90)]
        salida = seleccionar(datos, lambda p: p[0].startswith("S"))
        self.assertEqual(salida, [("Sur", 2023, 90)] * 2)

    def test_seleccion_vacia(self):
        """Devuelve una lista vacía sin datos o sin coincidencias."""
        self.assertEqual(seleccionar([], lambda p: True), [])
        self.assertEqual(seleccionar([("Luz", 2025, 80)], lambda p: False), [])

    def test_seleccion_independiente(self):
        """Crea otra lista aunque todas las películas cumplan."""
        datos = [("Sur", 2023, 90)]
        salida = seleccionar(datos, lambda p: True)
        self.assertEqual(salida, [("Sur", 2023, 90)])
        self.assertIsNot(salida, datos)
        self.assertEqual(datos, [("Sur", 2023, 90)])

    def test_consulta(self):
        """Extrae los años en el orden original sin alterar el catálogo."""
        datos = [("Luz", 2025, 80), ("Mar", 2024, 0), ("Sur", 2023, 90)]
        original = datos.copy()
        salida = consultar(datos, lambda p: p[2] >= 80, lambda p: p[1])
        self.assertEqual(salida, [2025, 2023])
        self.assertEqual(datos, original)
        self.assertIsNot(salida, datos)

    def test_valores_falsos(self):
        """Conserva el cero y las cadenas vacías que devuelve la transformación."""
        datos = [("Mar", 2024, 0), ("Mar", 2024, 0)]
        self.assertEqual(consultar(datos, lambda p: True, lambda p: p[2]), [0, 0])
        self.assertEqual(consultar(datos, lambda p: True, lambda p: ""), ["", ""])

    def test_consulta_vacia(self):
        """La consulta vacía o sin coincidencias devuelve una lista vacía."""
        self.assertEqual(consultar([], lambda p: True, lambda p: p[0]), [])
        datos = [("Sur", 2023, 90)]
        self.assertEqual(consultar(datos, lambda p: False, lambda p: p[1]), [])

    def test_llamadas(self):
        """Evalúa cada registro una vez y transforma solo los aceptados."""
        datos = [("Luz", 2025, 80), ("Sur", 2023, 90), ("Mar", 2024, 0)]
        revisadas = []
        elegidas = []

        def acepta(p):
            revisadas.append(p)
            return p[1] > 2023

        def extraer(p):
            elegidas.append(p)
            return (p[0], p[2])

        self.assertEqual(consultar(datos, acepta, extraer), [("Luz", 80), ("Mar", 0)])
        self.assertCountEqual(revisadas, datos)
        self.assertEqual(elegidas, [datos[0], datos[2]])
