## Pista 1 [subtotal-item]: Leer llaves de un mapa de forma segura

En Clojure los *keywords* funcionan como funciones sobre mapas y aceptan un valor por omisión como segundo argumento:

```clojure
(let [cantidad (:cantidad item 0)
      precio (:precio item 0)]
  ...)
```

Usa `(pos? cantidad)` para verificar que la cantidad sea estrictamente mayor a cero.

## Pista 2 [filtrar-por-categoria]: Devolver un vector al filtrar

`filter` devuelve una secuencia perezosa (*lazy sequence*). Para garantizar que `filtrar-por-categoria` regrese un vector, puedes usar `filterv` o envolver el resultado con `vec`:

```clojure
(filterv #(= categoria (:categoria %)) items)
```

## Pista 3 [resumen-pedido]: Acotar el descuento y encadenar con `->>`

Puedes acotar el porcentaje entre `0` y `100` con `(-> porcentaje-descuento (max 0) (min 100))`, y sumar los subtotales o cantidades válidas con el macro *thread-last* (`->>`):

```clojure
(->> items
     (map subtotal-item)
     (reduce + 0.0))
```
