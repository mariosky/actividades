## Pista 1 [crear-criterio]: Separa configuración y datos

Separa los argumentos que se conocen al configurar cada función de los que llegarán después. En la primera fábrica se conocen los límites. En la segunda, ya se conocen las dos funciones.

## Pista 2 [crear-criterio]: Define y devuelve la función interna

Dentro de `crear_criterio`, define una función de una sola película y combina las dos comparaciones con `and`. Devuelve la función interna por nombre. Sigue el mismo patrón en `crear_cartelera`, esta vez con un catálogo como parámetro interno.

## Pista 3 [crear-cartelera]: Filtra, ordena por puntaje y presenta

Realiza la selección dentro de la función que recibe el catálogo. Pasa los registros seleccionados a `sorted` con una clave que consulte solo el puntaje y con `reverse=True`. Aplica `presentar` después de ordenar, cuando todavía dispones de los tres campos.
