## Pista 1 [longitud]: Caso base y caso recursivo
Toda función recursiva sobre listas en Elixir suele empezar con la cláusula de la lista vacía `[]`:
```elixir
def longitud([]), do: 0
def longitud([_ | cola]), do: 1 + longitud(cola)
```

## Pista 2 [sumar-pares]: Verificar paridad en una guarda
En guardas `when` puedes usar `rem(h, 2) == 0` para comprobar si un entero es par (también funciona con números negativos como `-4`).

## Pista 3 [sumar-pares]: Orden de cláusulas en `sumar_pares/1`
La cláusula con guarda `when rem(h, 2) == 0` debe ir **antes** de `def sumar_pares([_ | t])`, para que solo los impares caigan en la última cláusula.
