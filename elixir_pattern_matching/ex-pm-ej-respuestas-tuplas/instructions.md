En Elixir es muy común representar resultados con tuplas etiquetadas `{:ok, valor}` y `{:error, motivo}`. Implementa el módulo `Respuesta` usando **múltiples cláusulas de función** (evita `if/else`).

## 1. Formatear mensajes con `mensaje/1`

Implementa `Respuesta.mensaje/1`:

- `{:ok, valor}` → `"Éxito: #{valor}"`
- `{:error, :no_encontrado}` → `"Recurso no encontrado"`
- `{:error, motivo}` (cualquier otro motivo) → `"Error: #{motivo}"`

```elixir
Respuesta.mensaje({:ok, 200})               # "Éxito: 200"
Respuesta.mensaje({:error, :no_encontrado}) # "Recurso no encontrado"
Respuesta.mensaje({:error, :timeout})       # "Error: timeout"
```

## 2. Extraer con valor por defecto en `extraer/2`

Implementa `Respuesta.extraer/2`:

- Si recibe `{:ok, valor}` y un valor por defecto, devuelve `valor`.
- Si recibe `{:error, _}`, devuelve el valor por defecto.

```elixir
Respuesta.extraer({:ok, "Ana"}, "Anónimo")        # "Ana"
Respuesta.extraer({:error, :vacio}, "Anónimo")    # "Anónimo"
```

## 3. Comparar con patrón en `mismo_valor?/2`

Implementa `Respuesta.mismo_valor?/2` usando **dos cláusulas de *pattern matching*** (repitiendo la variable en el primer patrón):

- Devuelve `true` si ambos argumentos son iguales.
- Devuelve `false` en caso contrario.

```elixir
Respuesta.mismo_valor?(:ok, :ok)   # true
Respuesta.mismo_valor?(10, 20)     # false
```
