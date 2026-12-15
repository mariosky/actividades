En la mayoría de los lenguajes imperativos, `=` significa *asignar un valor a una caja en memoria*. En Elixir, `=` es el **operador de *match*** (emparejamiento de patrones): evalúa si el patrón de la izquierda puede hacerse igual al valor de la derecha.

## 1. `=` como ecuación, no como asignación

Cuando una variable aparece a la izquierda, Elixir la liga al valor correspondiente para que ambos lados coincidan:

```elixir
x = 10      # x queda ligado a 10
10 = x      # ¡Válido! 10 coincide con 10
# 20 = x    # ** (MatchError) no match of right hand side value: 10
```

Si los dos lados no pueden coincidir, Elixir lanza un **`MatchError`** en lugar de fallar en silencio.

## 2. Desestructuración de tuplas

En Elixir es idiomático devolver tuplas etiquetadas con un átomo al inicio, como `{:ok, resultado}` o `{:error, motivo}`. Con *pattern matching* puedes verificar la etiqueta y extraer el valor en un solo paso:

```elixir
{:ok, temperatura} = {:ok, 23.5}
# temperatura -> 23.5

{:ok, x, y} = {:ok, 4, -2}
# x -> 4, y -> -2
```

Si la etiqueta no coincide, el *match* falla inmediatamente:

```elixir
# {:ok, valor} = {:error, :timeout}  -> MatchError
```

## 3. Desestructuración de listas: `[cabeza | cola]`

Una lista en Elixir es una lista enlazada simple. El patrón `[cabeza | cola]` separa el primer elemento (`cabeza`) del resto de la lista (`cola`):

```elixir
[primero | resto] = [10, 20, 30]
# primero -> 10
# resto   -> [20, 30]

[unico | vacia] = [99]
# unico -> 99
# vacia -> []
```

Un caso importante: `[h | t] = []` lanza **`MatchError`** porque una lista vacía no tiene cabeza.

## 4. El comodín `_` y el operador pin `^`

- Usa `_` (o un nombre con guion bajo como `_motivo`) para aceptar cualquier valor que **no necesitas usar**:

```elixir
{:error, _} = {:error, :sin_permiso}
[primero, _segundo, tercero] = [1, 2, 3]
```

- Por defecto, una variable a la izquierda puede **re-ligarse** a un valor nuevo. Si quieres comparar contra el **valor actual** de la variable sin re-ligarla, antepón el **operador pin (`^`)**:

```elixir
esperado = 42
^esperado = 42   # Coincide
# ^esperado = 99 # MatchError: esperaba exactamente 42
```

También puedes repetir una misma variable dentro de un mismo patrón para exigir que dos posiciones sean iguales:

```elixir
{a, a} = {5, 5}   # Coincide (a -> 5)
# {a, a} = {5, 6} # MatchError
```

## Resumen

- `=` intenta emparejar el patrón izquierdo con el valor derecho; si no coinciden, lanza `MatchError`.
- `{:ok, v}` y `[h | t]` permiten desestructurar tuplas y listas de forma declarativa.
- `_` ignora valores y `^var` exige coincidencia contra el valor ya ligado a `var`.
