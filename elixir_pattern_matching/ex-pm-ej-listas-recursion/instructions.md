Implementa el módulo `Listas` usando **desestructuración de listas (`[]` y `[h | t]`)**, **recursión** y **guardas `when`** (sin recurrir a `Enum`).

## 1. Primer elemento seguro en `primero/1`

Implementa `Listas.primero/1`:

- Si la lista está vacía `[]`, devuelve `:vacia`.
- Si tiene al menos un elemento `[h | _]`, devuelve `{:ok, h}`.

```elixir
Listas.primero([])         # :vacia
Listas.primero([10, 20])   # {:ok, 10}
```

## 2. Longitud recursiva en `longitud/1`

Implementa `Listas.longitud/1` contando recursivamente los elementos de la lista:

- Caso base `[]` → `0`.
- Caso recursivo `[_ | t]` → `1 + longitud(t)`.

```elixir
Listas.longitud([])           # 0
Listas.longitud([:a, :b, :c]) # 3
```

## 3. Sumar solo números pares en `sumar_pares/1`

Implementa `Listas.sumar_pares/1` usando tres cláusulas con guarda `when rem(h, 2) == 0`:

- `[]` → `0`
- `[h | t]` cuando `h` es par → `h + sumar_pares(t)`
- `[_ | t]` cuando no es par → `sumar_pares(t)`

```elixir
Listas.sumar_pares([1, 2, 3, 4, 6]) # 12
Listas.sumar_pares([1, 3, 5])       # 0
```
