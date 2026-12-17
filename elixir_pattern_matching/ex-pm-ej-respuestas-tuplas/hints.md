## Pista 1 [mensaje]: Orden de las cláusulas en `mensaje/1`
Coloca la cláusula específica `{:error, :no_encontrado}` **antes** de la cláusula general `{:error, motivo}`, de lo contrario esta última atraparía ambos casos.

## Pista 2 [extraer]: Ignorar el motivo con `_`
En `extraer/2`:
```elixir
def extraer({:ok, valor}, _defecto), do: valor
def extraer({:error, _}, defecto), do: defecto
```

## Pista 3 [mismo-valor]: Variable repetida en el patrón
En `mismo_valor?/2`, repetir `x` en la primera cláusula exige que ambos argumentos coincidan exactamente:
```elixir
def mismo_valor?(x, x), do: true
def mismo_valor?(_, _), do: false
```
