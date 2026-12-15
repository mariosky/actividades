# Tuplas en Python: inmutabilidad y desempaquetado

Una **tupla** (`tuple`) es una secuencia **ordenada** e **inmutable**. Al igual que una lista, soporta indexación, *slicing*, `len()` y recorridos con `for`, pero una vez creada **no puedes cambiar, agregar ni borrar sus elementos**.

## 1. Sintaxis y la trampa de la tupla de un elemento

Lo que realmente define una tupla en Python es la **coma**, no los paréntesis (aunque se acostumbra usar paréntesis por claridad):

```python
punto = (10, 25)
vacia = ()
un_elemento = (42,)   # Con coma -> tuple
no_es_tupla = (42)    # Sin coma -> int
```

Si intentas modificar una posición de una tupla, Python lanza `TypeError`:

```python
punto = (10, 25)
# punto[0] = 99  -> TypeError: 'tuple' object does not support item assignment
```

Para "actualizar" un registro representado como tupla, se construye una **tupla nueva**:

```python
punto_nuevo = (99, punto[1])
```

## 2. Desempaquetado (*unpacking*)

El desempaquetado permite asignar los elementos de una secuencia directamente a variables con nombre:

```python
coordenada = (4, -3)
x, y = coordenada
```

También sirve para intercambiar dos variables sin variable temporal:

```python
a, b = 10, 20
a, b = b, a  # a == 20, b == 10
```

### Desempaquetado extendido con `*`

Con `*` puedes capturar una parte variable de cualquier secuencia (siempre como `list`):

```python
primero, *medio, ultimo = [10, 20, 30, 40, 50]
# primero -> 10
# medio   -> [20, 30, 40]
# ultimo  -> 50
```

## 3. Retorno múltiple de funciones

Cuando una función en Python devuelve varios valores separados por coma, en realidad devuelve una **tupla**:

```python
def limites(valores):
    return min(valores), max(valores)

minimo, maximo = limites([8, 3, 15, 6])
# minimo -> 3, maximo -> 15
```

## 4. ¿Lista o tupla?

Una buena regla práctica en Python:

| Criterio | Usa **lista** (`[]`) | Usa **tupla** (`()`) |
|---|---|---|
| Naturaleza de datos | Colección **homogénea** (elementos del mismo tipo) | **Registro** fijo (cada posición tiene un significado) |
| Tamaño | Crece o disminuye durante la ejecución | Fijo y conocido de antemano |
| Mutabilidad | Necesitas modificar elementos | Quieres proteger contra cambios accidentales |
| Uso como clave de `dict` / en `set` | No permitido | Sí (si sus elementos también son inmutables) |
| Ejemplos | Lista de calificaciones, filas de una tabla | `(x, y)`, `(nombre, cantidad, precio)`, `(min, max)` |

En programas reales es muy común combinar ambas: una **lista de tuplas**, por ejemplo un inventario donde la colección crece o se filtra (lista), pero cada registro `(nombre, stock, precio)` tiene una estructura fija (tupla):

```python
inventario = [
    ("Teclado", 5, 450.0),
    ("Mouse", 0, 220.0),
]

for nombre, stock, precio in inventario:
    print(f"{nombre}: {stock} unidades a ${precio}")
```

## Resumen

- Las tuplas son secuencias **inmutables**; recuerda la coma final `(x,)` para tuplas de un solo elemento.
- El desempaquetado (`x, y = p` y `primero, *medio, ultimo = seq`) vuelve el código más expresivo y seguro.
- Combina listas para colecciones variables con tuplas para registros fijos.
