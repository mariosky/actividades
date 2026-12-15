## Pista 1: Filtrar sin mutar
Una comprensión de lista crea una lista nueva automáticamente:
```python
[c for c in calificaciones if c >= minima]
```

## Pista 2: Limitar al rango [0, 100]
Para asegurar que una calificación no pase de `100` ni baje de `0`, combina `min()` y `max()`:
```python
max(0, min(100, c + puntos))
```

## Pista 3: Ordenar sin mutar y rebanar
Recuerda que `calificaciones.sort()` modifica la lista original y devuelve `None`. Usa `sorted(calificaciones, reverse=True)` y aplica *slicing* `[:n]` (cuidando el caso `n <= 0`).
