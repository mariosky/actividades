## Pista 1 [aplicar]: Regla de cuenta inactiva primero
Si colocas esta cláusula al inicio de `aplicar/2`, protege automáticamente todos los comandos:
```elixir
def aplicar(%{activa: false}, _comando), do: {:error, :cuenta_inactiva}
```

## Pista 2 [aplicar]: Actualizar un campo de un mapa sin mutarlo
Captura tanto el campo `saldo` como el mapa completo `cuenta`:
```elixir
def aplicar(%{saldo: s, activa: true} = cuenta, {:depositar, monto}) when monto > 0 do
  {:ok, %{cuenta | saldo: s + monto}}
end
```

## Pista 3 [aplicar-todos]: Encadenar `aplicar_todos/2` con `case`
```elixir
def aplicar_todos(cuenta, []), do: {:ok, cuenta}

def aplicar_todos(cuenta, [cmd | resto]) do
  case aplicar(cuenta, cmd) do
    {:ok, nueva_cuenta} -> aplicar_todos(nueva_cuenta, resto)
    {:error, motivo} -> {:error, motivo}
  end
end
```
