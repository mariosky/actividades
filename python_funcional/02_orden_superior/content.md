El cineclub puede pedir los títulos de los estrenos o los puntajes de las películas de cierto año. En ambas consultas se recorre el mismo catálogo. Vamos a separar las dos decisiones que cambian de una consulta a otra. ¿Qué películas nos interesan? ¿Qué dato queremos obtener de cada una?

## 1. Pasar una función como argumento

En Python se dice que las funciones son **objetos de primera clase** porque podemos asignarlas a variables, pasarlas como argumentos y devolverlas como resultados. Una **función de orden superior** recibe al menos una función o devuelve una función. Basta con que se cumpla una de esas condiciones.

Consideremos el cálculo del cubo de un número. En el siguiente ejemplo, `llama_funcion` se encarga de aplicar una operación a un argumento y quien la llama elige la operación.

```python
def cubo(x):
    return x * x * x

def llama_funcion(f, x):
    return f(x)

operacion = cubo
print(operacion(3))                # -> 27
print(llama_funcion(cubo, 3))      # -> 27
print(llama_funcion(abs, -3))      # -> 3
# llama_funcion(cubo(3), 2)        # TypeError: se intentaría llamar al entero 27.
```

La asignación a `operacion` conserva una referencia a la función. En la segunda llamada, `f` recibe esa misma función y `x` recibe 3. El último renglón ilustra un error común. Python evaluaría primero `cubo(3)` y luego trataría de ejecutar `27(2)`.

Una expresión `lambda` crea una función anónima cuyo cuerpo es una sola expresión. Resulta práctica si la operación es breve y solo se usa en ese lugar. Por ejemplo, para ordenar por puntaje podemos indicar cómo obtener el tercer campo de cada tupla `(titulo, anio, puntaje)`.

```python
peliculas = [
    ("How to Train Your Dragon", 2025, 80),
    ("Prisoners", 2013, 81),
    ("The Substance", 2024, 71),
]
ordenadas = sorted(peliculas, key=lambda p: p[2], reverse=True)
print([p[2] for p in ordenadas])  # -> [81, 80, 71]
print(peliculas[0][2])            # -> 80
```

La función anónima recibe una película a la vez. Con `reverse=True`, los puntajes mayores aparecen primero. El ordenamiento es **estable**, de modo que dos películas con el mismo puntaje conservan su orden relativo de llegada. Si necesitas reutilizar el criterio o explicar varias condiciones, conviene darle un nombre con `def`.

## 2. Seleccionar y transformar

Una función que responde una pregunta con un valor booleano se llama **predicado**. Si queremos los títulos de las películas posteriores a 2023, el predicado necesita consultar el año. Por eso conviene seleccionar los registros completos antes de extraer el título.

```python
def es_reciente(pelicula):
    return pelicula[1] > 2023

def titulo(pelicula):
    return pelicula[0]

recientes = filter(es_reciente, peliculas)
titulos = map(titulo, recientes)
print(list(titulos))  # -> ['How to Train Your Dragon', 'The Substance']
print(list(titulos))  # -> []
```

Tanto `filter` como `map` devuelven **iteradores**. La evaluación es *perezosa* porque el trabajo se realiza conforme se solicitan elementos. Al construir la primera lista, `filter` revisa el año 2025 y entrega la tupla a `map`, que extrae el título. La película de 2013 se descarta antes de llegar a `titulo`. La de 2024 sí pasa. Al terminar, el iterador queda agotado.

Una manera de observar el avance es solicitar un solo resultado con `next`. Vamos a convertir cadenas a enteros para seguir el recorrido sin distraernos con los campos del catálogo.

```python
numeros = map(int, ["1", "3", "10"])
print(next(numeros))  # -> 1
print(list(numeros))  # -> [3, 10]
print(list(numeros))  # -> []
```

Aunque el segundo recorrido ya terminó, las cadenas de la lista original siguen disponibles. Para repetir la operación completa se puede crear otro iterador o conservar la lista de resultados desde la primera consulta.

### Evaluación estricta (*eager*) y evaluación perezosa (*lazy*)

El comportamiento de `filter` y `map` responde a una distinción importante en programación funcional. En la **evaluación estricta** (*eager*), todos los componentes de una expresión se evalúan antes de usar el resultado; en la **evaluación no estricta o perezosa** (*lazy*), un término solo se calcula cuando hace falta.

Por defecto, Python evalúa los argumentos y elementos de una lista de forma estricta. Si intentamos construir una lista que contiene `3 / 0`, la expresión falla de inmediato aunque `len` no necesite conocer el valor del tercer elemento:

```python
# Evaluación estricta: falla al construir la lista aunque len solo necesite su tamaño
# len([1, 2, 3 / 0])  # -> ZeroDivisionError: division by zero
```

En cambio, los operadores lógicos `or` y `and` aplican evaluación no estricta (cortocircuito): como el lado izquierdo de `or` ya es `True`, Python nunca evalúa la división entre cero. Algo parecido sucede cuando `map` prepara un iterador: la operación se pospone hasta que alguien solicita cada elemento con `next` o `list`.

```python
if True or 3 / 0:
    print("Se evitó evaluar 3 / 0")  # -> Se evitó evaluar 3 / 0

perezoso = map(lambda x: 10 // x, [2, 5, 0])
print(next(perezoso))  # -> 5
print(next(perezoso))  # -> 2 (todavía no se evalúa el 0)
# next(perezoso)       # -> ZeroDivisionError: integer division or modulo by zero
```

En lenguajes funcionales puramente perezosos como Haskell, esta idea permite incluso definir listas infinitas como `naturales = [0..]` y pedir solo los primeros cinco valores con `take 5 naturales`, sin quedarse atrapado en un ciclo infinito. En Python logramos un efecto equivalente con iteradores (`map`, `filter`) y generadores.

| Expresión | ¿Qué hace con cada elemento? | Resultado inmediato |
| --- | --- | --- |
| `filter(acepta, datos)` | Lo conserva si pasa la prueba. | Un iterador |
| `map(extraer, datos)` | Calcula `extraer(elemento)`. | Un iterador |
| `[extraer(p) for p in datos if acepta(p)]` | Lo transforma si pasa la prueba. | Una lista |
| `sorted(datos, key=clave)` | Usa su clave para ordenarlo. | Una lista |

## 3. Cambiar la consulta sin cambiar el recorrido

La comprensión de listas de Python recuerda a la notación de Haskell. En ambos casos se puede expresar de qué colección partimos, qué condición se exige y qué se calcula. Para practicar, vamos a dejar que quien haga la consulta elija qué dato extraer de las películas recientes.

```python
def consultar_recientes(catalogo, extraer):
    return [extraer(p) for p in catalogo if es_reciente(p)]

print(consultar_recientes(peliculas, titulo))          # -> ['How to Train Your Dragon', 'The Substance']
print(consultar_recientes(peliculas, lambda p: p[2]))  # -> [80, 71]
print(consultar_recientes([], titulo))                 # -> []
```

El parámetro `extraer` recibe una función que opera sobre una tupla. Observa que el filtro sigue fijo en 2023. Podríamos recibir también el predicado como argumento. Queda otra pregunta interesante. Si cada ciclo de cine establece un año distinto, ¿cómo podemos preparar varios predicados sin recurrir a una variable global?

## 4. Conservar un parámetro en una clausura

Antes de volver al cineclub, analicemos el ejemplo del multiplicador. Se define una función interna que usa tanto su propio parámetro `x` como el parámetro `factor` de la función exterior. La función exterior actúa como **fábrica de funciones**.

```python
def clausura(factor):
    def multiplica(x):
        return factor * x
    return multiplica

por_siete = clausura(7)
por_dos = clausura(2)
print(por_siete(5))                 # -> 35
print(por_dos(5))                   # -> 10
print(por_siete(1))                 # -> 7
print(list(map(por_dos, [-1, 0])))  # -> [-2, 0]
```

Se llama **clausura** (*closure*) a la función junto con los vínculos que conserva con su entorno léxico. En `multiplica`, Python busca `factor` en la función donde se definió `multiplica`. Ese vínculo sigue disponible una vez que termina la ejecución de `clausura`. Cada llamada a la fábrica establece su propio vínculo.

El mecanismo se parece al encapsulamiento en programación orientada a objetos. Al construir un objeto podemos guardar su configuración en atributos. Aquí la función devuelta conserva acceso a su configuración. Fíjate en `return multiplica`. Si escribiéramos `return multiplica(5)`, la fábrica entregaría un número y ya no podríamos elegir el argumento más adelante.

## 5. Del multiplicador al predicado

Para fijar un año de referencia podemos seguir el mismo patrón. Ahora la función interna recibe una película y devuelve un booleano. Antes de ejecutar el ejemplo, predice si una película de 2024 pasará cada una de las dos pruebas.

```python
def posteriores_a(anio):
    def acepta(pelicula):
        return pelicula[1] > anio
    return acepta

desde_2024 = posteriores_a(2023)
desde_2025 = posteriores_a(2024)
print(desde_2024(peliculas[2]))              # -> True
print(desde_2025(peliculas[2]))              # -> False
print(list(map(titulo, filter(desde_2025, peliculas))))  # -> ['How to Train Your Dragon']
```

La comparación es estricta. El año 2024 supera a 2023 y queda fuera al compararlo con 2024. Para incluir el año de referencia se usaría `>=`. También se puede capturar una función, por ejemplo, la encargada de presentar cada película. En ese caso interesa distinguir cuándo se configura la consulta y cuándo se le entrega el catálogo.

Toma en cuenta que una clausura conserva el acceso a una variable. Si esta se refiere a una lista que alguien modifica, la función puede observar esos cambios. La pureza depende también de los datos que se capturan y del comportamiento de las funciones recibidas.

## Resumen

- Pasa `cubo` cuando se requiera una función y usa `cubo(3)` cuando se requiera su resultado.
- Filtra los registros antes de extraer los campos que vas a mostrar.
- Convierte el iterador en lista si necesitas recorrer varias veces los resultados.
- Prueba dos clausuras de la misma fábrica alternando sus llamadas para comprobar que conservan configuraciones independientes.
