# Procesamiento de calificaciones con listas

Estás construyendo un módulo pequeño para analizar las calificaciones de un grupo (enteros entre `0` y `100`). Un requisito importante es **no modificar nunca la lista original** recibida como parámetro.

## 1. Filtra calificaciones aprobatorias

Implementa `filtrar_aprobadas(calificaciones, minima=70)` para devolver una **nueva lista** solo con las calificaciones mayores o iguales a `minima`, conservando el orden original.

```python
filtrar_aprobadas([65, 80, 70, 55, 92])       # [80, 70, 92]
filtrar_aprobadas([65, 80, 70, 92], minima=80) # [80, 92]
```

## 2. Aplica puntos extra con tope en 100

Implementa `agregar_bono(calificaciones, puntos)` para devolver una **nueva lista** sumando `puntos` a cada calificación, sin rebasar `100` ni bajar de `0`.

```python
agregar_bono([65, 95, 100], 10)  # [75, 100, 100]
```

La lista `calificaciones` original debe permanecer intacta.

## 3. Obtén las N mejores calificaciones

Implementa `top_n(calificaciones, n)` para devolver una nueva lista con las `n` calificaciones más altas ordenadas de **mayor a menor**.

- Si `n <= 0`, devuelve una lista vacía `[]`.
- Si `n` es mayor que la cantidad de elementos, devuelve todas las calificaciones ordenadas de mayor a menor.
- No modifiques la lista original.

```python
top_n([72, 95, 88, 95, 60], 3)  # [95, 95, 88]
top_n([72, 95], 5)              # [95, 72]
top_n([72, 95], 0)              # []
```
