Erlang fue el lenguaje que dio origen a la máquina virtual **BEAM** y cuya sintaxis (inspirada en Prolog) heredó Elixir años después. Comparar ambos lenguajes sobre el mismo tema —*pattern matching*— ayuda a entender qué pertenece al paradigma funcional de la BEAM y qué es decisión sintáctica de cada lenguaje.

## 1. Variables en Mayúscula, átomos en minúscula

En Erlang, la primera letra determina qué es cada identificador:

- **Variables:** empiezan con **Mayúscula** o `_` (`Valor`, `Saldo`, `_Motivo`).
- **Átomos:** empiezan con **minúscula** (`ok`, `error`, `no_encontrado`, `true`, `false`).
- **Fin de expresión o función:** punto `.` (a diferencia de `end` en Elixir).

| Concepto | Elixir | Erlang |
|---|---|---|
| Átomo | `:ok`, `:error` | `ok`, `error` |
| Variable | `valor`, `saldo` | `Valor`, `Saldo` |
| Comodín | `_`, `_motivo` | `_`, `_Motivo` |
| Re-ligar variable | Permitido (usa `^x` para fijar) | **Prohibido** (asignación única) |
| Error de match | `MatchError` | `{badmatch, Valor}` |

## 2. Asignación única: por qué Erlang no tiene operador `^`

En Erlang una variable solo puede ligarse **una vez** en su ámbito. Una vez ligada, volver a escribirla a la izquierda de `=` exige automáticamente coincidencia con su valor actual:

```erlang
X = 42,
X = 42,   %% Coincide sin necesidad de operador pin
%% X = 99. -> ** exception error: no match of right hand side value 99 (badmatch)
```

Igual que en Elixir, repetir una variable en un patrón exige igualdad:

```erlang
{A, A} = {5, 5}.  %% Coincide (A = 5)
```

## 3. Desestructuración de tuplas y listas `[H | T]`

Las tuplas etiquetadas son igual de centrales en Erlang:

```erlang
{ok, Temperatura} = {ok, 23.5},
{error, _} = {error, sin_permiso}.
```

Y las listas se desestructuran exactamente igual con `[Cabeza | Cola]`:

```erlang
[Primero | Resto] = [10, 20, 30].
%% Primero = 10
%% Resto   = [20, 30]
```

## 4. Estructura mínima de un módulo en Erlang

Todo código en Erlang vive dentro de un archivo `<nombre>.erl` que declara explícitamente qué funciones exporta con `-export([...]).`:

```erlang
-module(saludo).
-export([hola/1]).

hola(Nombre) ->
    "Hola, " ++ Nombre.
```

## Resumen

- En Erlang las **variables empiezan en Mayúscula** y los **átomos en minúscula**.
- Las variables son de **asignación única**, por lo que `=` compara contra el valor ligado sin operador `^`.
- Cada módulo declara `-module(nombre).` y `-export([funcion/aridad]).`.
