En Elixir, el estado nunca se muta: cada operación recibe el estado actual y un comando, y devuelve `{:ok, nuevo_estado}` o `{:error, motivo}`.

Una cuenta se representa como un mapa `%{saldo: numero, activa: booleano}`. Implementa el módulo `Cuenta`.

## 1. Aplicar un comando individual en `aplicar/2`

Implementa `Cuenta.aplicar(cuenta, comando)` manejando estos casos con *pattern matching* y guardas:

1. Si la cuenta está inactiva (`%{activa: false}`), devuelve `{:error, :cuenta_inactiva}` sin importar el comando.
2. Comando `{:depositar, monto}`:
   - Si `monto > 0`, devuelve `{:ok, %{cuenta | saldo: saldo + monto}}`.
   - Si `monto <= 0`, devuelve `{:error, :monto_invalido}`.
3. Comando `{:retirar, monto}`:
   - Si `monto <= 0`, devuelve `{:error, :monto_invalido}`.
   - Si `monto > saldo`, devuelve `{:error, :fondos_insuficientes}`.
   - En otro caso (`monto > 0 and monto <= saldo`), devuelve `{:ok, %{cuenta | saldo: saldo - monto}}`.
4. Comando `:desactivar`:
   - Devuelve `{:ok, %{cuenta | activa: false}}`.

```elixir
cuenta = %{saldo: 100, activa: true}
Cuenta.aplicar(cuenta, {:depositar, 50})  # {:ok, %{saldo: 150, activa: true}}
Cuenta.aplicar(cuenta, {:retirar, 200})   # {:error, :fondos_insuficientes}
```

## 2. Procesar una lista de comandos en `aplicar_todos/2`

Implementa `Cuenta.aplicar_todos(cuenta, comandos)` para aplicar recursivamente cada comando de la lista sobre el estado actualizado:

- Si la lista está vacía `[]`, devuelve `{:ok, cuenta}`.
- Si un comando devuelve `{:ok, nueva_cuenta}`, continúa con el resto de la lista.
- Si algún comando devuelve `{:error, motivo}`, **detén la ejecución** y devuelve `{:error, motivo}` inmediatamente.

```elixir
cuenta = %{saldo: 100, activa: true}
Cuenta.aplicar_todos(cuenta, [{:depositar, 50}, {:retirar, 30}])
# {:ok, %{saldo: 120, activa: true}}
```
