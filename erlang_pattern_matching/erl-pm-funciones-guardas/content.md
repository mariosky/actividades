En Erlang, la puntuación organiza todo el programa: **comas (`,`)** separan expresiones dentro de una cláusula, **punto y coma (`;`)** separa cláusulas alternativas de la misma función, y **punto (`.`)** termina la función completa.

## 1. Múltiples cláusulas y guardas `when`

Al igual que en Elixir, las cláusulas se evalúan **de arriba hacia abajo**:

```erlang
-module(clasificador).
-export([signo/1]).

signo(N) when N > 0 -> positivo;
signo(0)            -> cero;
signo(N) when N < 0 -> negativo.
```

En guardas de Erlang, `,` significa **AND** (`andalso`) y `;` significa **OR** (`orelse`). También puedes escribir `andalso` / `orelse` explícitamente y usar operadores como `rem` (módulo entero):

```erlang
es_par(N) when N rem 2 =:= 0 -> true;
es_par(_)                    -> false.
```

> Nota: `=:=` compara igualdad exacta (tipo y valor, equivalente a `===` en Elixir), mientras que `==` compara igualdad numérica (`1 == 1.0` es `true`, pero `1 =:= 1.0` es `false`).

## 2. Mapas en Erlang: `=>` para crear, `:=` para hacer match y actualizar

Observa la diferencia clave entre crear un mapa y hacer *pattern matching* sobre él:

```erlang
Cuenta = #{saldo => 100, activa => true}.

%% Pattern matching parcial usando :=
aplicar(#{activa := false}, _Cmd) ->
    {error, cuenta_inactiva};
aplicar(#{saldo := S, activa := true} = Cuenta, {depositar, Monto}) when Monto > 0 ->
    {ok, Cuenta#{saldo := S + Monto}}.
```

- Al crear un mapa nuevo usas `=>`.
- Al hacer *pattern matching* o actualizar una clave existente usas `:=` (si la clave no existiera al actualizar con `:=`, Erlang falla en lugar de insertar una clave mal escrita).

## 3. Expresiones `case ... of ... end` y recursión sobre listas

Las cláusulas dentro de `case` también se separan con `;` (sin `;` en la última antes de `end`):

```erlang
aplicar_todos(Cuenta, []) ->
    {ok, Cuenta};
aplicar_todos(Cuenta, [Cmd | Resto]) ->
    case aplicar(Cuenta, Cmd) of
        {ok, NuevaCuenta} -> aplicar_todos(NuevaCuenta, Resto);
        {error, Motivo}   -> {error, Motivo}
    end.
```

Y para listas:

```erlang
sumar([]) -> 0;
sumar([H | T]) -> H + sumar(T).
```

## Resumen

- Separa cláusulas de una función con **`;`** y cierra la última con **`.`**.
- Usa `rem` y `andalso` en guardas `when`.
- En mapas usa `=>` al construir y `:=` al hacer *pattern matching* o actualizar claves existentes.
