# Listas en Python: indexación, slicing y mutabilidad

En Python, una **lista** (`list`) es una secuencia **ordenada** y **mutable** de elementos. Es una de las estructuras más usadas porque permite almacenar colecciones que cambian de tamaño y contenido durante la ejecución del programa.

## 1. Creación e indexación

Las listas se escriben entre corchetes `[]` y sus índices comienzan en `0`. Python también soporta **índices negativos** para contar desde el final:

```python
calificaciones = [85, 92, 78, 95, 88]

primera = calificaciones[0]    # 85
ultima = calificaciones[-1]    # 88
penultima = calificaciones[-2] # 95
```

| Índice positivo | `0` | `1` | `2` | `3` | `4` |
|---|---|---|---|---|---|
| Valor | `85` | `92` | `78` | `95` | `88` |
| Índice negativo | `-5` | `-4` | `-3` | `-2` | `-1` |

## 2. Rebanado (*slicing*)

El *slicing* extrae una **nueva sublista** usando la sintaxis `lista[inicio:fin:paso]`. El índice `inicio` se incluye, pero `fin` **se excluye**:

```python
nums = [10, 20, 30, 40, 50, 60]

nums[1:4]   # [20, 30, 40]
nums[:3]    # [10, 20, 30]  (desde el inicio)
nums[3:]    # [40, 50, 60]  (hasta el final)
nums[::2]   # [10, 30, 50]  (de dos en dos)
nums[::-1]  # [60, 50, 40, 30, 20, 10] (invertida)
```

Un detalle práctico: el *slicing* **no lanza `IndexError`** si el rango se pasa del tamaño de la lista; simplemente llega hasta donde haya elementos:

```python
[1, 2][:10]  # [1, 2]
```

## 3. Mutabilidad y efectos secundarios

Como las listas son **mutables**, asignar una lista a otra variable **no crea una copia**; ambas variables apuntan al mismo objeto en memoria:

```python
original = [1, 2, 3]
alias = original
alias.append(4)

print(original)  # [1, 2, 3, 4]  ¡También cambió!
```

Si quieres trabajar sin alterar la lista original, crea una copia superficial con `original.copy()` o `list(original)` (o `original[:]`).

## 4. Métodos que mutan vs. funciones que devuelven una copia

Uno de los errores más frecuentes en Python es confundir operaciones **en sitio** (*in-place*, devuelven `None`) con funciones que devuelven una **nueva lista**:

| Acción | Muta en sitio (devuelve `None`) | Devuelve nueva lista (no muta) |
|---|---|---|
| Agregar al final | `xs.append(x)` | `xs + [x]` |
| Agregar varios | `xs.extend(otros)` | `xs + otros` |
| Ordenar | `xs.sort()` | `sorted(xs)` |
| Invertir | `xs.reverse()` | `xs[::-1]` o `list(reversed(xs))` |

```python
puntajes = [70, 95, 80]

ordenados = sorted(puntajes, reverse=True)
# ordenados -> [95, 80, 70]
# puntajes  -> [70, 95, 80] (intacta)
```

## 5. Comprensiones de listas (*list comprehensions*)

Para filtrar o transformar elementos sin mutar la lista original, las comprensiones de listas son claras y concisas:

```python
calificaciones = [65, 80, 92, 55, 74]

aprobadas = [c for c in calificaciones if c >= 70]
# [80, 92, 74]

con_bono = [min(c + 5, 100) for c in calificaciones]
# [70, 85, 97, 60, 79]
```

## Resumen

- Las listas son secuencias ordenadas y **mutables**.
- Usa `lista[inicio:fin:paso]` para obtener sublistas nuevas sin modificar la original.
- Prefiere `sorted(xs)` y comprensiones de listas cuando necesites preservar la lista de entrada sin efectos secundarios.
