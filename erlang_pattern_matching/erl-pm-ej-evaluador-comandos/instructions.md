Implementa el módulo `cuenta` en **Erlang** (contraparte directa del reto en Elixir). Una cuenta se representa como un mapa `#{saldo => Numero, activa => Booleano}`.

## 1. Aplicar un comando individual en `aplicar/2`

Implementa `cuenta:aplicar(Cuenta, Comando)`:

1. Si la cuenta está inactiva (`#{activa := false}`), devuelve `{error, cuenta_inactiva}` sin importar el comando.
2. Comando `{depositar, Monto}`:
   - Si `Monto > 0`, devuelve `{ok, Cuenta#{saldo := Saldo + Monto}}`.
   - Si `Monto =< 0`, devuelve `{error, monto_invalido}`.
3. Comando `{retirar, Monto}`:
   - Si `Monto =< 0`, devuelve `{error, monto_invalido}`.
   - Si `Monto > Saldo`, devuelve `{error, fondos_insuficientes}`.
   - En otro caso, devuelve `{ok, Cuenta#{saldo := Saldo - Monto}}`.
4. Comando `desactivar`:
   - Devuelve `{ok, Cuenta#{activa := false}}`.

> Ojo con la sintaxis de comparación en Erlang: "menor o igual" se escribe **`=<`** (no `<=`).

```erlang
Cuenta = #{saldo => 100, activa => true},
cuenta:aplicar(Cuenta, {depositar, 50}),  %% {ok, #{saldo => 150, activa => true}}
cuenta:aplicar(Cuenta, {retirar, 200}).   %% {error, fondos_insuficientes}
```

## 2. Procesar una lista de comandos en `aplicar_todos/2`

Implementa `cuenta:aplicar_todos(Cuenta, Comandos)`:

- Si la lista es `[]`, devuelve `{ok, Cuenta}`.
- Si un comando devuelve `{ok, NuevaCuenta}`, continúa recursivamente con el resto.
- Si algún comando devuelve `{error, Motivo}`, detén el proceso y devuelve `{error, Motivo}`.
