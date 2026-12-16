(ns pedidos.resumen)

(defn- redondear-2 [valor]
  (/ (Math/round (* (double valor) 100.0)) 100.0))

(defn subtotal-item
  "Calcula el subtotal de un artículo; devuelve 0 si la cantidad no es positiva."
  [item]
  (let [cantidad (:cantidad item 0)
        precio (:precio item 0)]
    (if (pos? cantidad)
      (* precio cantidad)
      0)))

(defn filtrar-por-categoria
  "Devuelve un vector con los artículos que pertenecen a la categoría dada."
  [items categoria]
  (filterv #(= categoria (:categoria %)) items))

(defn resumen-pedido
  "Devuelve {:total-articulos ... :subtotal ... :total ...} aplicando el descuento acotado."
  [items porcentaje-descuento]
  (let [pct (-> (double porcentaje-descuento) (max 0.0) (min 100.0))
        total-articulos (->> items
                             (map #(:cantidad % 0))
                             (filter pos?)
                             (reduce + 0))
        subtotal (->> items
                      (map subtotal-item)
                      (reduce + 0.0)
                      redondear-2)
        total (redondear-2 (* subtotal (- 1.0 (/ pct 100.0))))]
    {:total-articulos total-articulos
     :subtotal subtotal
     :total total}))
