# Tuplas, retorno múltiple y desempaquetado

En este ejercicio practicarás tres usos clásicos de las tuplas en Python: devolver varios resultados juntos, trabajar con coordenadas `(x, y)` y usar desempaquetado extendido (`*`).

## 1. Resumen estadístico como tupla

Implementa `resumen_puntajes(puntajes)` para recibir una secuencia no vacía de números y devolver una **tupla de 3 elementos**: `(minimo, maximo, promedio)`, donde `promedio` está redondeado a 2 decimales (`round(..., 2)`).

```python
resumen_puntajes([80, 90, 100])  # (80, 100, 90.0)
resumen_puntajes([7, 8, 9, 10])  # (7, 10, 8.5)
```

## 2. Intercambia extremos con desempaquetado

Implementa `intercambiar_extremos(secuencia)` para devolver una **tupla nueva** con el primer y el último elemento intercambiados, conservando igual los elementos intermedios.

- Si la secuencia tiene 0 o 1 elementos, devuélvela convertida a `tuple` sin cambios.

```python
intercambiar_extremos([10, 20, 30, 40])  # (40, 20, 30, 10)
intercambiar_extremos(("a", "b"))        # ("b", "a")
intercambiar_extremos([99])              # (99,)
intercambiar_extremos([])                # ()
```

## 3. Distancia Manhattan entre dos coordenadas

Implementa `distancia_manhattan(p1, p2)` donde `p1` y `p2` son tuplas `(x, y)`. La distancia Manhattan se define como:

`abs(x1 - x2) + abs(y1 - y2)`

```python
distancia_manhattan((1, 2), (4, 6))    # 7
distancia_manhattan((-2, 3), (2, -1))  # 8
```
