## Pista 1 [resumen-puntajes]: Retorno de tupla
En `resumen_puntajes`, puedes calcular el promedio con `round(sum(puntajes) / len(puntajes), 2)` y devolver directamente `(min(puntajes), max(puntajes), promedio)`.

## Pista 2 [intercambiar-extremos]: Desempaquetado extendido con `*`
Cuando la secuencia tiene al menos 2 elementos, el desempaquetado con `*` resuelve el intercambio en dos líneas:
```python
primero, *medio, ultimo = secuencia
return (ultimo, *medio, primero)
```

## Pista 3 [distancia-manhattan]: Desempaquetar coordenadas
En `distancia_manhattan(p1, p2)`, desempaqueta las tuplas directamente:
```python
x1, y1 = p1
x2, y2 = p2
```
