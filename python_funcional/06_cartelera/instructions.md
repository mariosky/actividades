El cineclub publica varias carteleras cada semana. Cada ciclo tiene sus propios requisitos y su manera de presentar las películas. El objetivo es configurar cada cartelera una vez y volver a utilizarla cada vez que llegue un catálogo.

En este reto vas a escribir dos fábricas de funciones en el mismo archivo. Cada película es una tupla `(titulo, anio, puntaje)`, con título de tipo `str`, año entero y puntaje entero de 0 a 100. Trabaja con funciones puras, sin variables globales, impresiones ni cambios al catálogo.

## 1. Crea el criterio de admisión

Implementa `crear_criterio(anio_minimo, puntaje_minimo)`. Recibe dos enteros y devuelve una clausura que acepta una película y regresa un booleano. Deben cumplirse **ambos mínimos**, incluida la igualdad. Cada criterio debe conservar sus propios límites.

Prueba dos criterios sobre el mismo registro y después revisa los límites por separado.

```python
ciclo = crear_criterio(2020, 80)
estrenos = crear_criterio(2025, 0)
print(ciclo(("Sur", 2020, 80)))       # -> True
print(estrenos(("Sur", 2020, 80)))    # -> False
print(ciclo(("Mar", 2024, 79)))       # -> False
print(ciclo(("Luz", 2019, 95)))       # -> False
print(estrenos(("Sol", 2025, 0)))     # -> True
```

Sur alcanza los dos mínimos de su ciclo. La creación de `estrenos` deja intacto el criterio anterior. Observa que el año de Mar por sí solo es insuficiente para admitirla.

## 2. Prepara una cartelera reutilizable

Implementa `crear_cartelera(acepta, presentar)`. Recibe dos funciones y devuelve una clausura que espera una lista de películas. Puedes pasar como `acepta` el resultado de la primera tarea o cualquier otro predicado sobre una película. La función `presentar` recibe una película y devuelve el dato que se mostrará.

Cada vez que se llame a la clausura con un catálogo, realiza estas operaciones en orden.

1. Selecciona los registros que cumplen `acepta`.
2. Ordénalos de mayor a menor puntaje. Conserva las repeticiones y el orden original entre películas empatadas.
3. Aplica `presentar` una vez por cada registro seleccionado, en el orden obtenido. Devuelve una lista nueva de esos resultados. Si la entrada está vacía o nadie cumple, devuelve `[]`.

Usa los criterios anteriores para preparar dos carteleras con distintos formatos de salida.

```python
datos = [("Sur", 2020, 80), ("Sol", 2025, 0), ("Mar", 2024, 95), ("Luz", 2025, 80)]
titulos = crear_cartelera(ciclo, lambda p: p[0])
fichas = crear_cartelera(estrenos, lambda p: (p[0], p[2]))

print(titulos(datos))                  # -> ['Mar', 'Sur', 'Luz']
print(fichas(datos))                   # -> [('Luz', 80), ('Sol', 0)]
print(titulos([("Norte", 2021, 87)]))  # -> ['Norte']
print(fichas([("Mar", 2024, 95)]))     # -> []
print(titulos([]))                     # -> []
print(datos[0])                        # -> ('Sur', 2020, 80)
```

Mar encabeza la primera cartelera por su puntaje. En el empate, Sur precede a Luz aunque el orden alfabético sea el inverso. Un error común es guardar los resultados en la fábrica y acumular registros entre semanas. La consulta del segundo catálogo solo debe incluir a Norte.
