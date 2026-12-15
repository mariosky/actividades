Este ejercicio es la contraparte en **Erlang** del primer ejercicio de Elixir para que compares ambos lenguajes sobre el mismo problema. Implementa el módulo `respuesta` usando **cláusulas separadas por `;` y cerradas con `.`**.

## 1. Formatear mensajes con `mensaje/1`

Implementa `respuesta:mensaje/1` devolviendo cadenas (listas de caracteres):

- `{ok, Valor}` cuando `Valor` es entero → `"Exito: " ++ integer_to_list(Valor)`
- `{ok, Valor}` cuando `Valor` es lista/cadena → `"Exito: " ++ Valor`
- `{error, no_encontrado}` → `"Recurso no encontrado"`
- `{error, Motivo}` cuando `Motivo` es átomo → `"Error: " ++ atom_to_list(Motivo)`

```erlang
respuesta:mensaje({ok, 200}).               %% "Exito: 200"
respuesta:mensaje({ok, "guardado"}).        %% "Exito: guardado"
respuesta:mensaje({error, no_encontrado}).  %% "Recurso no encontrado"
respuesta:mensaje({error, timeout}).        %% "Error: timeout"
```

## 2. Extraer con valor por defecto en `extraer/2`

Implementa `respuesta:extraer/2`:

- `{ok, Valor}` y `Defecto` → `Valor`.
- `{error, _}` y `Defecto` → `Defecto`.

```erlang
respuesta:extraer({ok, "Ana"}, "Anonimo").     %% "Ana"
respuesta:extraer({error, vacio}, "Anonimo").  %% "Anonimo"
```

## 3. Comparar con patrón en `mismo_valor/2`

Implementa `respuesta:mismo_valor/2` usando dos cláusulas:

- Devuelve `true` si ambos argumentos coinciden (`mismo_valor(X, X) -> true;`).
- Devuelve `false` en caso contrario (`mismo_valor(_, _) -> false.`).

```erlang
respuesta:mismo_valor(ok, ok).   %% true
respuesta:mismo_valor(10, 20).   %% false
```
