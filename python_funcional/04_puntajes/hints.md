## Pista 1 [ajustar-puntaje]: Empieza por el cálculo sin límites

Primero calcula la suma para una sola película. ¿Qué tendría que pasar si obtienes exactamente 0 o exactamente 100?

## Pista 2 [ajustar-puntaje]: Acota el resultado entre 0 y 100

Puedes usar dos condiciones o combinar `max` y `min`. El máximo con cero descarta los negativos y el mínimo con cien descarta los valores mayores que cien.

## Pista 3 [ajustar-catalogo]: Construye una nueva lista sin mutar la entrada

Al recorrer la lista, desempaqueta cada tupla en tres nombres y arma una nueva tupla reutilizando `ajustar_puntaje` sobre el tercer campo. Comprueba que la lista original no cambie incluso si `cambio` es cero.
