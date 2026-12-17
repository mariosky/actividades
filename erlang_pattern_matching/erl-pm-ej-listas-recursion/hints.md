## Pista 1 [longitud]: Caso base y recursivo
```erlang
longitud([]) -> 0;
longitud([_ | T]) -> 1 + longitud(T).
```

## Pista 2 [sumar-pares]: Operador `rem` en Erlang
A diferencia de Elixir (`rem(h, 2) == 0`), en Erlang `rem` es infijo: `H rem 2 =:= 0`.

## Pista 3 [sumar-pares]: Orden de las cláusulas
Coloca `sumar_pares([H | T]) when H rem 2 =:= 0 -> ...;` antes de `sumar_pares([_ | T]) -> ... .`.
