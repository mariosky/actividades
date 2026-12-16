(ns pedidos.resumen-test
  (:require [clojure.test :refer [deftest is testing]]
            [pedidos.resumen :as r]))

(def pedido-ejemplo
  [{:nombre "Cuaderno" :precio 45.0 :cantidad 2 :categoria :papeleria}
   {:nombre "Memoria USB" :precio 180.0 :cantidad 1 :categoria :tecnologia}
   {:nombre "Pluma" :precio 12.5 :cantidad 4 :categoria :papeleria}])

(deftest subtotal-item-positivo
  (testing "Calcula el subtotal de un artículo con cantidad positiva"
    (is (= 50.0 (r/subtotal-item {:nombre "Pluma" :precio 12.5 :cantidad 4 :categoria :papeleria})))
    (is (= 90.0 (r/subtotal-item {:nombre "Cuaderno" :precio 45.0 :cantidad 2 :categoria :papeleria})))))

(deftest subtotal-item-no-positivo
  (testing "Devuelve 0 cuando la cantidad de un artículo es cero, negativa o falta"
    (is (= 0 (r/subtotal-item {:nombre "Goma" :precio 8.0 :cantidad 0 :categoria :papeleria})))
    (is (= 0 (r/subtotal-item {:nombre "Lápiz" :precio 5.0 :cantidad -3 :categoria :papeleria})))
    (is (= 0 (r/subtotal-item {:nombre "Regla" :precio 15.0 :categoria :papeleria})))))

(deftest filtrar-categoria-existente
  (testing "Filtra artículos por categoría conservando el orden en un vector"
    (let [resultado (r/filtrar-por-categoria pedido-ejemplo :papeleria)]
      (is (vector? resultado))
      (is (= ["Cuaderno" "Pluma"] (mapv :nombre resultado))))))

(deftest filtrar-categoria-ausente
  (testing "Devuelve un vector vacío cuando ningún artículo coincide con la categoría"
    (let [resultado (r/filtrar-por-categoria pedido-ejemplo :libros)]
      (is (vector? resultado))
      (is (= [] resultado)))))

(deftest resumen-pedido-con-descuento
  (testing "Calcula el resumen del pedido con descuento válido y redondeo a dos decimales"
    (is (= {:total-articulos 7 :subtotal 320.0 :total 288.0}
           (r/resumen-pedido pedido-ejemplo 10)))
    (is (= {:total-articulos 3 :subtotal 99.99 :total 84.99}
           (r/resumen-pedido [{:nombre "Folder" :precio 33.33 :cantidad 3 :categoria :papeleria}] 15)))))

(deftest resumen-pedido-casos-borde
  (testing "Acota descuentos fuera de rango, ignora cantidades no positivas y maneja pedido vacío"
    (is (= {:total-articulos 0 :subtotal 0.0 :total 0.0}
           (r/resumen-pedido [] 20)))
    (is (= {:total-articulos 2 :subtotal 100.0 :total 100.0}
           (r/resumen-pedido [{:nombre "Libro" :precio 50.0 :cantidad 2 :categoria :libros}
                              {:nombre "Cancelado" :precio 99.0 :cantidad -1 :categoria :libros}]
                             -15)))
    (is (= {:total-articulos 2 :subtotal 100.0 :total 0.0}
           (r/resumen-pedido [{:nombre "Libro" :precio 50.0 :cantidad 2 :categoria :libros}]
                             150)))))
