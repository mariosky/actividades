## Pista 1 [valor-total]: Desempaquetar en el ciclo o comprensión
Puedes desempaquetar cada tupla directamente al recorrer la lista:
```python
sum(cantidad * precio for _, cantidad, precio in inventario)
```
El guion bajo `_` indica por convención que ese elemento no se usa en el cálculo.

## Pista 2 [productos-agotados]: Filtrar solo los nombres
```python
[nombre for nombre, cantidad, _ in inventario if cantidad == 0]
```

## Pista 3 [actualizar-stock]: Reconstruir una tupla inmutable
Como las tuplas no se pueden modificar en sitio, crea una nueva tupla `(item_nombre, max(0, cantidad + delta), precio)` cuando `item_nombre == nombre`, y conserva `(item_nombre, cantidad, precio)` en el resto.
