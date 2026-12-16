El cineclub quiere comparar los puntajes originales con los que se obtendrían al aplicar una corrección uniforme. Conserva el catálogo de entrada para que el equipo pueda ensayar varios ajustes sobre los mismos datos.

## 1. Ajusta un puntaje

Implementa `ajustar_puntaje(puntaje, cambio)`. El puntaje es un entero de 0 a 100 y el cambio es cualquier entero. Suma el cambio y devuelve el resultado como entero dentro del intervalo de 0 a 100, incluidos ambos extremos. Si la suma sale del intervalo, devuelve el extremo más cercano.

Antes de trabajar con el catálogo, revisa una suma ordinaria, las dos salidas del intervalo y un ajuste de cero puntos.

```python
print(ajustar_puntaje(71, 4))    # -> 75
print(ajustar_puntaje(98, 5))    # -> 100
print(ajustar_puntaje(3, -10))   # -> 0
print(ajustar_puntaje(80, 0))    # -> 80
```

En el segundo caso la suma alcanza 103, por lo que se devuelve 100. El tercer caso aplica la misma regla en el extremo inferior.

## 2. Construye el catálogo corregido

Implementa `ajustar_catalogo(peliculas, cambio)`. Recibirás una lista de tuplas `(titulo, anio, puntaje)` con título de tipo `str` y año y puntaje enteros. Reutiliza `ajustar_puntaje` para devolver una **lista nueva** de tuplas con el mismo formato. Conserva títulos, años, orden y repeticiones, incluso cuando el cambio sea cero. Ambas funciones deben ser puras. Devuelve los resultados sin imprimirlos.

Comprueba qué ocurre si aplicas dos correcciones distintas al mismo catálogo.

```python
datos = [("Luz", 2025, 98), ("Sur", 2013, 3)]
print(ajustar_catalogo(datos, 5))   # -> [('Luz', 2025, 100), ('Sur', 2013, 8)]
print(ajustar_catalogo(datos, -4))  # -> [('Luz', 2025, 94), ('Sur', 2013, 0)]
print(datos)                        # -> [('Luz', 2025, 98), ('Sur', 2013, 3)]
print(ajustar_catalogo([], 5))      # -> []
```

El segundo ajuste parte de 98 y 3. Un error común es reemplazar los registros en la lista recibida, lo que haría que el segundo cálculo partiera de 100 y 8.
