En el cineclub de la universidad queremos comparar el catálogo que recibimos con una versión ordenada por año. Si al preparar la segunda lista cambiamos también la primera, ¿cómo recuperamos el orden de llegada? Antes de elegir una operación conviene preguntarnos qué se podrá observar cuando termine la llamada.

## 1. ¿Qué cambia durante una suma?

Python es un lenguaje **multiparadigma**. Podemos escribir paso a paso cómo se modifica un acumulador o expresar qué valores queremos sumar. Consideremos primero el estilo imperativo. Para un entero `n` mayor o igual que cero, vamos a sumar los enteros desde cero hasta `n` sin incluirlo.

```python
def suma_enteros(n):
    total = 0
    for i in range(n):
        total += i
    return total

print(suma_enteros(5))  # -> 10
print(suma_enteros(0))  # -> 0
print(suma_enteros(5))  # -> 10
```

En la primera llamada se suman 0, 1, 2, 3 y 4. En la segunda, el ciclo no se ejecuta y se regresa el valor inicial. Al volver a llamar a la función con 5, el acumulador vuelve a empezar en cero. La asignación a `total` es local y nadie fuera de la función puede observar sus valores intermedios.

Para entender qué parte del cálculo importa a quien lo utiliza, podemos sustituir el ciclo por la suma de un rango o por la fórmula de Gauss. Toma en cuenta que el último término es `n - 1`.

```python
n = 5
print(sum(range(n)))     # -> 10
print(n * (n - 1) // 2)  # -> 10
# Error común al incluir el 5 en la suma
print(n * (n + 1) // 2)  # -> 15
```

La última expresión calcula otra suma. Conocer los límites exactos del problema nos permite cambiar la implementación y verificar que se conserva el resultado para cada entrada válida.

## 2. Dos condiciones para hablar de pureza

Una **función pura** devuelve el mismo valor para los mismos argumentos y su evaluación carece de **efectos secundarios** observables. Modificar una lista que recibió, escribir en un archivo o imprimir en pantalla son ejemplos de esos efectos. Los `print` de la sección anterior están fuera de la función para que podamos observar los resultados por separado.

Conviene examinar las dos condiciones de manera independiente. Supongamos que el cineclub acepta películas con un puntaje mínimo y que alguien cambia ese límite entre dos consultas.

```python
minimo = 80

def se_acepta(puntaje):
    return puntaje >= minimo

print(se_acepta(75))  # -> False
minimo = 70
print(se_acepta(75))  # -> True
```

La función solo leyó la variable global. Aun así, conocer el argumento 75 fue insuficiente para predecir el resultado. Si el límite forma parte de la decisión, podemos hacerlo explícito en los parámetros.

```python
def cumple_minimo(puntaje, minimo):
    return puntaje >= minimo

print(cumple_minimo(75, 80))  # -> False
print(cumple_minimo(75, 70))  # -> True
print(cumple_minimo(80, 80))  # -> True
```

Ahora podemos sustituir `cumple_minimo(80, 80)` por `True` en una condición sin cambiar el comportamiento del programa. A esta propiedad de una expresión se le llama **transparencia referencial**. Para entender por qué también importan los efectos secundarios, veamos qué pasa si una llamada devuelve siempre la suma correcta y además modifica sus datos.

## 3. Dos nombres para una misma lista

Al asignar una lista a otra variable, ambos nombres se refieren al mismo objeto. Antes de ejecutar el ejemplo, trata de predecir qué puntaje aparecerá primero al consultar `original`.

```python
def sumar_ordenando(datos):
    datos.sort()
    return sum(datos)

original = [80, 81, 71]
copia = original  # Error común: se creó otro nombre para la misma lista.
print(sumar_ordenando(copia))  # -> 232
print(original)                # -> [71, 80, 81]
print(copia is original)       # -> True
```

Si sustituyéramos la llamada por 232, el primer puntaje seguiría siendo 80. La suma coincide, pero la lista que observa el resto del programa cambia. En este caso basta con usar `sum(datos)` porque el orden de los enteros es irrelevante para la suma.

Cuando sí interesa el orden, Python ofrece dos operaciones con consecuencias distintas. En la tabla suponemos que `datos` es una lista de enteros.

| Expresión | Valor que devuelve | ¿Qué pasa con la entrada? |
| --- | --- | --- |
| `datos.sort()` | `None` | Se ordena la misma lista. |
| `sorted(datos)` | Una lista nueva y ordenada | Conserva su orden. |
| `datos.copy()` | Una copia superficial | Conserva su orden y comparte los elementos con la copia. |

Prueba ahora con el catálogo. Para concentrarnos en la consulta, de cada película vamos a conservar únicamente la tupla `(titulo, anio, puntaje)`. La función que se pasa como argumento a `key` indica qué dato se compara al ordenar.

```python
peliculas = [
    ("How to Train Your Dragon", 2025, 80),
    ("Prisoners", 2013, 81),
    ("The Substance", 2024, 71),
]

def obtener_anio(pelicula):
    return pelicula[1]

por_anio = sorted(peliculas, key=obtener_anio)
print([p[1] for p in por_anio])    # -> [2013, 2024, 2025]
print([p[1] for p in peliculas])   # -> [2025, 2013, 2024]
```

La película más antigua queda al principio de `por_anio`. La primera posición de `peliculas` sigue ocupada por el registro de 2025. Compartir las tuplas es adecuado aquí porque todos sus campos son cadenas o enteros, que son inmutables.

## 4. Construir un resultado a partir de cada registro

Supongamos que ahora necesitamos una escala de cero a diez. Una **lista por comprensión** permite indicar cómo obtener cada registro nuevo. Al desempaquetar la tupla podemos referirnos a sus campos por nombre y conservar los que siguen iguales.

```python
def cambiar_escala(catalogo):
    return [(titulo, anio, puntos / 10) for titulo, anio, puntos in catalogo]

muestra = [("Prisoners", 2013, 81), ("The Substance", 2024, 71)]
print(cambiar_escala(muestra))  # -> [('Prisoners', 2013, 8.1), ('The Substance', 2024, 7.1)]
print(muestra[0])               # -> ('Prisoners', 2013, 81)
print(cambiar_escala([]))       # -> []
```

Cada tupla de salida se construye con el título, el año y el puntaje convertido. Si la lista está vacía, la comprensión crea una lista vacía. Puedes verificar la independencia de las listas agregando un elemento al resultado y consultando de nuevo el tamaño de la entrada.

En la práctica también habrá que respetar un intervalo. Para ensayar con la escala de cero a diez, observa qué hace cada extremo por separado.

```python
print(max(0, -3))  # -> 0
print(min(10, 12))  # -> 10
print(min(10, 8))   # -> 8
```

El máximo con cero establece un límite inferior y el mínimo con diez establece el superior. Al corregir una medición, primero calcula el valor corregido y después revisa los límites de la escala.

## Resumen

- Identifica qué datos se leen y cuáles pueden cambiar fuera de la función.
- Sustituye mentalmente una llamada por su resultado y revisa si se pierde algún efecto.
- Usa `sorted` cuando necesites conservar el orden de entrada.
- Construye registros nuevos con una comprensión y comprueba el caso vacío.
