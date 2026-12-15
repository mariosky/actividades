Implementa el módulo `listas` en **Erlang** usando desestructuración (`[]` y `[H | T]`), recursión y guardas `when` (sin usar el módulo estándar `lists`).

## 1. Primer elemento seguro en `primero/1`

- `primero([])` → `vacia`
- `primero([H | _])` → `{ok, H}`

```erlang
listas:primero([]).        %% vacia
listas:primero([10, 20]).  %% {ok, 10}
```

## 2. Longitud recursiva en `longitud/1`

- `longitud([])` → `0`
- `longitud([_ | T])` → `1 + longitud(T)`

```erlang
listas:longitud([]).         %% 0
listas:longitud([a, b, c]).  %% 3
```

## 3. Sumar solo números pares en `sumar_pares/1`

Usa la guarda `when H rem 2 =:= 0`:

- `sumar_pares([])` → `0`
- `sumar_pares([H | T]) when H rem 2 =:= 0` → `H + sumar_pares(T)`
- `sumar_pares([_ | T])` → `sumar_pares(T)`

```erlang
listas:sumar_pares([1, 2, 3, 4, 6]).  %% 12
listas:sumar_pares([1, 3, 5]).        %% 0
```
