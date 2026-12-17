## Pista 1 [aplicar]: Regla de cuenta inactiva primero
```erlang
aplicar(#{activa := false}, _Comando) ->
    {error, cuenta_inactiva};
```

## Pista 2 [aplicar]: Operador `=<` y actualización con `:=`
Recuerda que en Erlang "menor o igual" es `=<` y actualizar una clave existente de un mapa usa `:=`:
```erlang
aplicar(#{saldo := S, activa := true} = Cuenta, {depositar, Monto}) when Monto > 0 ->
    {ok, Cuenta#{saldo := S + Monto}};
```

## Pista 3 [aplicar-todos]: `case ... of ... end` en `aplicar_todos/2`
```erlang
aplicar_todos(Cuenta, []) ->
    {ok, Cuenta};
aplicar_todos(Cuenta, [Cmd | Resto]) ->
    case aplicar(Cuenta, Cmd) of
        {ok, NuevaCuenta} -> aplicar_todos(NuevaCuenta, Resto);
        {error, Motivo}   -> {error, Motivo}
    end.
```
