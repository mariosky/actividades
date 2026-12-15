# Reto: Inventario con listas de tuplas

En una tienda pequeña, el inventario se representa como una **lista de tuplas**, donde cada tupla tiene la forma `(nombre, cantidad, precio_unitario)`:

```python
inventario = [
    ("Teclado", 5, 450.0),
    ("Mouse", 0, 220.0),
    ("Monitor", 2, 3200.0),
]
```

## 1. Calcula el valor total del inventario

Implementa `valor_total(inventario)` para devolver la suma de `cantidad * precio_unitario` de todos los productos, redondeada a 2 decimales (`round(..., 2)`). Si el inventario está vacío, devuelve `0.0`.

```python
valor_total(inventario)  # 8650.0
```

## 2. Lista los productos agotados

Implementa `productos_agotados(inventario)` para devolver una **lista con los nombres** (solo el `str`) de los productos cuya `cantidad == 0`, manteniendo el orden original.

```python
productos_agotados(inventario)  # ["Mouse"]
```

## 3. Actualiza el stock sin mutar el inventario original

Implementa `actualizar_stock(inventario, nombre, delta)` para devolver una **nueva lista de tuplas** donde el producto cuyo nombre coincide con `nombre` cambia su cantidad a `max(0, cantidad + delta)`.

- Los demás productos quedan intactos.
- Si `nombre` no existe en el inventario, devuelve una copia de la lista sin cambios.
- No modifiques la lista `inventario` recibida como parámetro.

```python
actualizar_stock(inventario, "Mouse", 10)
# [("Teclado", 5, 450.0), ("Mouse", 10, 220.0), ("Monitor", 2, 3200.0)]
```
