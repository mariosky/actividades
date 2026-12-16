El comité del cineclub pide los títulos de los estrenos y el equipo de programación necesita los años de las películas mejor calificadas. Vamos a resolver las dos consultas con el mismo recorrido y funciones distintas.

En ambas tareas, `peliculas` es una lista de tuplas `(titulo, anio, puntaje)`. El título es una cadena, el año es un entero y el puntaje es un entero de 0 a 100. Las funciones que recibes como argumentos son puras y trabajan con una tupla completa. Devuelve listas nuevas sin modificar la entrada ni imprimir.

## 1. Selecciona los registros

Implementa `seleccionar(peliculas, acepta)`. El predicado `acepta` devuelve un booleano. Evalúalo una vez por cada registro y conserva las tuplas que pasen la prueba, en el orden de entrada y con sus repeticiones.

Por ejemplo, el comité considera recientes las películas posteriores a 2023. Observa el resultado para una película de ese mismo año.

```python
datos = [("Sur", 2023, 90), ("Luz", 2025, 80), ("Mar", 2024, 0)]

def reciente(p):
    return p[1] > 2023

print(seleccionar(datos, reciente))               # -> [('Luz', 2025, 80), ('Mar', 2024, 0)]
print(seleccionar(datos, lambda p: p[2] > 90))    # -> []
print(seleccionar([], reciente))                  # -> []
```

Sur queda fuera por su año. Mar pasa el filtro incluso con cero puntos porque el criterio solo consulta el año. Cuando nadie cumple la condición, el resultado es una lista vacía.

## 2. Elige qué dato devolver

Implementa `consultar(peliculas, acepta, extraer)`. Reutiliza la selección anterior y aplica `extraer` una vez a cada película aceptada, en orden. Devuelve la lista de los resultados, incluidos los valores como `0` o una cadena vacía. La función `extraer` puede devolver cualquier tipo de dato y solo debe recibir registros que pasaron el filtro.

Prueba las dos solicitudes del cineclub y después cambia el dato que se extrae. Utiliza el catálogo y la función del ejemplo anterior.

```python
print(consultar(datos, reciente, lambda p: p[0]))             # -> ['Luz', 'Mar']
print(consultar(datos, lambda p: p[2] >= 80, lambda p: p[1]))  # -> [2023, 2025]
print(consultar(datos, reciente, lambda p: p[2]))             # -> [80, 0]
print(consultar([], reciente, lambda p: p[0]))                # -> []
```

En la tercera consulta, el cero pertenece al resultado. Un error común es filtrar después de extraer el puntaje. En ese momento ya se perdió el año que necesitaba el predicado.
