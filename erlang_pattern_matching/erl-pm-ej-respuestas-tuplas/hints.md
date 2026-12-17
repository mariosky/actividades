## Pista 1 [mensaje]: Guardas de tipo en `mensaje/1`
En Erlang no hay interpolación automática `#{...}` como en Elixir; usa guardas `is_integer(Valor)` e `is_list(Valor)` junto con `integer_to_list/1` y `atom_to_list/1`:
```erlang
mensaje({ok, Valor}) when is_integer(Valor) ->
    "Exito: " ++ integer_to_list(Valor);
mensaje({ok, Valor}) when is_list(Valor) ->
    "Exito: " ++ Valor;
```

## Pista 2 [mensaje]: Cláusula específica antes de la general
Pon `mensaje({error, no_encontrado}) -> "Recurso no encontrado";` antes de `mensaje({error, Motivo}) when is_atom(Motivo) -> ... .`.

## Pista 3: Puntuación en Erlang
Recuerda separar cada cláusula con `;` y terminar la última cláusula de cada función con `.`.
