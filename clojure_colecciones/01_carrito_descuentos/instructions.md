En Clojure es muy común modelar registros con **mapas inmutables** y procesarlos encadenando funciones puras como `filter`, `map` y `reduce`. En lugar de modificar una lista en sitio, cada paso produce una nueva colección o un valor acumulado.

En este ejercicio vas a implementar un pequeño módulo en el espacio de nombres `pedidos.resumen` para calcular el resumen de una orden de compra en una papelería universitaria. Cada artículo del pedido se representa como un mapa con la forma:

```clojure
{:nombre "Cuaderno profesional"
 :precio 45.0
 :cantidad 2
 :categoria :papeleria}
```

## Tareas

Implementa las siguientes tres funciones en el namespace `pedidos.resumen`:

### 1. `subtotal-item`

Recibe un mapa `item` y devuelve el producto de `:precio` por `:cantidad`.

- Si `:cantidad` es menor o igual a `0` (o no existe la llave), devuelve `0`.

```clojure
(subtotal-item {:nombre "Pluma" :precio 12.5 :cantidad 4 :categoria :papeleria})
;; => 50.0

(subtotal-item {:nombre "Goma" :precio 8.0 :cantidad 0 :categoria :papeleria})
;; => 0
```

### 2. `filtrar-por-categoria`

Recibe una colección `items` y un keyword `categoria`. Devuelve un **vector** con únicamente los artículos cuya `:categoria` coincida con `categoria`, conservando su orden original.

```clojure
(def pedido
  [{:nombre "Cuaderno" :precio 45.0 :cantidad 2 :categoria :papeleria}
   {:nombre "Memoria USB" :precio 180.0 :cantidad 1 :categoria :tecnologia}
   {:nombre "Pluma" :precio 12.5 :cantidad 4 :categoria :papeleria}])

(filtrar-por-categoria pedido :papeleria)
;; => [{:nombre "Cuaderno" :precio 45.0 :cantidad 2 :categoria :papeleria}
;;     {:nombre "Pluma" :precio 12.5 :cantidad 4 :categoria :papeleria}]

(filtrar-por-categoria pedido :libros)
;; => []
```

### 3. `resumen-pedido`

Recibe una colección `items` y un número `porcentaje-descuento`, y devuelve un mapa con tres llaves:

- `:total-articulos`: suma de `:cantidad` de los artículos cuya cantidad sea mayor a `0`.
- `:subtotal`: suma de `(subtotal-item item)` de todos los artículos, redondeada a 2 decimales (`double`).
- `:total`: `:subtotal` después de aplicar `porcentaje-descuento`, redondeado a 2 decimales (`double`).

Toma en cuenta estas reglas para los casos borde:

- Si `porcentaje-descuento` es menor que `0`, trátalo como `0`.
- Si `porcentaje-descuento` es mayor que `100`, trátalo como `100`.
- Si `items` está vacío, devuelve `{:total-articulos 0 :subtotal 0.0 :total 0.0}`.

```clojure
(resumen-pedido pedido 10)
;; => {:total-articulos 7 :subtotal 320.0 :total 288.0}

(resumen-pedido [] 15)
;; => {:total-articulos 0 :subtotal 0.0 :total 0.0}
```

## Recomendación

Para redondear a dos decimales en Clojure (y Babashka) puedes definir una función auxiliar:

```clojure
(defn redondear-2 [valor]
  (/ (Math/round (* (double valor) 100.0)) 100.0))
```
