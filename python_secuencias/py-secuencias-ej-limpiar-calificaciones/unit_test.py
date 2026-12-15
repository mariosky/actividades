class Test(unittest.TestCase):
    def test_filtrar_aprobadas_por_defecto(self):
        """Filtra calificaciones mayores o iguales a 70 conservando el orden"""
        datos = [65, 80, 70, 55, 92]
        self.assertEqual(filtrar_aprobadas(datos), [80, 70, 92])
        self.assertEqual(datos, [65, 80, 70, 55, 92])

    def test_filtrar_aprobadas_minima_personalizada(self):
        """Respeta una calificación mínima personalizada"""
        self.assertEqual(filtrar_aprobadas([65, 80, 70, 92], minima=80), [80, 92])
        self.assertEqual(filtrar_aprobadas([50, 60], minima=70), [])

    def test_agregar_bono_con_tope(self):
        """Suma el bono sin pasar de 100 ni mutar la lista original"""
        datos = [65, 95, 100]
        self.assertEqual(agregar_bono(datos, 10), [75, 100, 100])
        self.assertEqual(datos, [65, 95, 100])

    def test_agregar_bono_negativo_con_piso(self):
        """No permite calificaciones menores a 0 cuando el ajuste es negativo"""
        self.assertEqual(agregar_bono([5, 50], -10), [0, 40])

    def test_top_n_basico_sin_mutar(self):
        """Devuelve las N mejores calificaciones de mayor a menor sin mutar la entrada"""
        datos = [72, 95, 88, 95, 60]
        self.assertEqual(top_n(datos, 3), [95, 95, 88])
        self.assertEqual(datos, [72, 95, 88, 95, 60])

    def test_top_n_mayor_que_longitud(self):
        """Cuando n supera el tamaño de la lista, devuelve todos los elementos ordenados"""
        self.assertEqual(top_n([72, 95], 5), [95, 72])

    def test_top_n_cero_o_negativo(self):
        """Devuelve lista vacía cuando n es cero o negativo"""
        self.assertEqual(top_n([72, 95, 88], 0), [])
        self.assertEqual(top_n([72, 95, 88], -2), [])
