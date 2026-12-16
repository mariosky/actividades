En este video de la serie [*The Power of Prolog*](https://www.metalevel.at/prolog/dcg), **Markus Triska** explica cómo funcionan las **Gramáticas de Cláusulas Definidas (DCGs)** en Prolog moderno, por qué conviene pensarlas como descripciones declarativas de listas y cómo aprovecharlas junto con `phrase/2` y `phrase/3`.

## Puntos clave para observar durante el video

- **Listas de diferencias sin ruido:** las DCGs eliminan la necesidad de pasar manualmente dos argumentos extra (`Ls0`, `Ls`) para ir consumiendo o construyendo listas.
- **Misma gramática, múltiples usos:** una DCG pura permite validar entradas, descomponer estructuras y generar ejemplos automáticamente.
- **Separación limpia con `phrase/2`:** invoca siempre las DCGs mediante `phrase/2` o `phrase/3` (de `library(dcgs)` en Scryer Prolog) en lugar de llamar al predicado expandido con argumentos ocultos.
- **Meta-programación y estado:** el uso de argumentos en no-terminales y metas Prolog entre `{ ... }` permite describir tanto gramáticas formales como transformaciones con estado implícito.

## Para practicar en tu terminal con `scryer-prolog`

Después de ver el video, abre `scryer-prolog` y prueba estas ideas directamente en el REPL:

```prolog
:- use_module(library(dcgs)).
:- use_module(library(lists)).

% Prueba generar cadenas en orden creciente de longitud
% ?- length(Ls, _), phrase(tu_regla, Ls).
```

1. Escribe una DCG pequeña que describa listas de ceros y unos con el mismo número de `'0'` que de `'1'` consecutivos (`""`, `"01"`, `"0011"`, `"000111"`, ...) y verifica tanto el reconocimiento como la generación infinita con `;`.
2. Combina tu consulta con `length(Ls, 6), phrase(tu_regla, Ls).` para comprobar cómo Prolog limita la búsqueda a una longitud exacta.
3. Complementa este video con la lectura [Gramáticas de Cláusulas Definidas (DCGs) en Scryer Prolog](/activity/prolog-dcg-scryer) para ver ejemplos con `library(clpz)` y búsqueda bidireccional de rutas.
