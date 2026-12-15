class Test(unittest.TestCase):
    def setUp(self):
        self.inventario = [
            ("Teclado", 5, 450.0),
            ("Mouse", 0, 220.0),
            ("Monitor", 2, 3200.0),
        ]

    def test_valor_total_basico(self):
        """Calcula el valor total multiplicando cantidad por precio"""
        self.assertEqual(valor_total(self.inventario), 8650.0)

    def test_valor_total_vacio_y_decimales(self):
        """Maneja inventario vacío y redondea a dos decimales"""
        self.assertEqual(valor_total([]), 0.0)
        self.assertEqual(valor_total([("Cable", 3, 19.99)]), 59.97)

    def test_productos_agotados(self):
        """Devuelve los nombres de los productos con stock en cero en orden"""
        self.assertEqual(productos_agotados(self.inventario), ["Mouse"])
        self.assertEqual(productos_agotados([("A", 1, 10.0)]), [])

    def test_actualizar_stock_incremento_sin_mutar(self):
        """Incrementa el stock creando una nueva lista sin modificar el original"""
        copia_original = list(self.inventario)
        nuevo = actualizar_stock(self.inventario, "Mouse", 10)
        self.assertEqual(nuevo[1], ("Mouse", 10, 220.0))
        self.assertEqual(self.inventario, copia_original)
        self.assertIsNot(nuevo, self.inventario)

    def test_actualizar_stock_no_baja_de_cero(self):
        """Limita el stock mínimo a cero cuando el descuento supera la existencia"""
        nuevo = actualizar_stock(self.inventario, "Monitor", -5)
        self.assertEqual(nuevo[2], ("Monitor", 0, 3200.0))

    def test_actualizar_stock_producto_inexistente(self):
        """Devuelve una copia sin cambios cuando el producto no existe"""
        nuevo = actualizar_stock(self.inventario, "Webcam", 4)
        self.assertEqual(nuevo, self.inventario)
        self.assertIsNot(nuevo, self.inventario)
