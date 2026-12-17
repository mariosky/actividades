## Pista 1 [ajustar-puntaje]

Primero calcula la suma para una sola película. ¿Qué tendría que pasar si obtienes exactamente 0 o exactamente 100?

## Pista 2 [ajustar-catalogo]

Puedes usar dos condiciones o combinar `max` y `min`. El máximo con cero descarta los negativos y el mínimo con cien descarta los valores mayores que cien.

## Pista 3 [ajustar-catalogo]

Al recorrer la lista, desempaca cada tupla en tres nombres. En una comprensión puedes formar otra tupla con los dos primeros campos y el resultado de llamar a `ajustar_puntaje` con el tercero y el cambio.
