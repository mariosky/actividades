En Prolog, una **Gramática de Cláusulas Definidas** (*Definite Clause Grammar* o **DCG**) es una notación integrada en el lenguaje para describir **listas**. Aunque su nombre sugiere únicamente análisis sintáctico (*parsing*), en realidad una DCG bien escrita funciona en múltiples direcciones: la misma definición sirve para **validar** si una lista pertenece a un lenguaje, **extraer** información estructurada de ella y **generar** todas las cadenas válidas, incluso cuando el lenguaje es infinito.

En esta lectura trabajaremos directamente con **Scryer Prolog** en la terminal. Una gran ventaja de Scryer Prolog es que, por defecto, las cadenas entre comillas dobles como `"hola"` se representan como listas de caracteres (`[h, o, l, a]`), lo cual hace que escribir y depurar DCGs sobre texto sea mucho más limpio y legible.

## Primeros pasos con `library(dcgs)` y `phrase/2`

Para usar DCGs en Scryer Prolog conviene cargar el módulo `library(dcgs)` (y `library(lists)` si vamos a trabajar con `length/2`). Una regla DCG utiliza el operador `-->` en lugar de `:-`.

Guarda el siguiente archivo como `dcg_ejemplos.pl`:

```prolog
:- use_module(library(dcgs)).
:- use_module(library(lists)).
:- use_module(library(clpz)).

saludo --> "hola ", nombre.

nombre --> "ana".
nombre --> "luis".
nombre --> "sofia".
```

Ahora ábrelo en tu terminal con `scryer-prolog dcg_ejemplos.pl` y prueba la misma gramática con **`phrase/2`** en dos direcciones: primero para **reconocer** una cadena y después para **generar** todas las posibles presionando `;` (o espacio) en el REPL:

```prolog
?- phrase(saludo, "hola ana").
   true
;  false.

?- phrase(saludo, S).
   S = "hola ana"
;  S = "hola luis"
;  S = "hola sofia".
```

Observa que nunca escribimos un ciclo ni dos funciones distintas (`parsear` y `generar`): describimos la relación entre la gramática y la lista, y el motor de búsqueda de Prolog se encarga de recorrerla en ambos sentidos.

Si además quieres analizar solo un **prefijo** y conservar el resto de la lista sin consumir, usa **`phrase/3`**:

```prolog
?- phrase("hola ", "hola luis", Resto).
   Resto = "luis".
```

## Generación infinita y enumeración justa con `length/2`

Muchas gramáticas interesantes describen **infinitas** cadenas válidas. Considera una DCG que describe cero o más letras `"a"`, y otra que describe cadenas de paréntesis balanceados:

```prolog
as --> [].
as --> "a", as.

parentesis --> [].
parentesis --> "(", parentesis, ")", parentesis.
```

Si consultas `phrase(as, Ls)` en la terminal, Scryer Prolog comenzará a entregarte soluciones válidas una por una, indefinidamente, cada vez que presiones `;`:

```prolog
?- phrase(as, Ls).
   Ls = []
;  Ls = "a"
;  Ls = "aa"
;  Ls = "aaa"
;  ...
```

Sin embargo, en gramáticas con **dos o más llamadas recursivas** como `parentesis`, pedir `phrase(parentesis, Ls)` sin acotar hará que Prolog profundice indefinidamente por la primera rama (`"()"`, `"(())"`, `"((()))"`, ...) sin mostrar nunca `"()()"`.

Para obtener una **enumeración justa por longitud creciente** (*iterative deepening*), coloca `length(Ls, _)` (o una longitud fija como `length(Ls, 4)`) **antes** de `phrase/2`:

```prolog
?- length(P, 4), phrase(parentesis, P).
   P = "()()"
;  P = "(())"
;  false.

?- length(P, _), phrase(parentesis, P).
   P = []
;  P = "()"
;  P = "()()"
;  P = "(())"
;  ...
```

Toma en cuenta que este truco (`length/2` antes de `phrase/2`) es una de las técnicas más útiles de Prolog moderno porque convierte búsquedas en profundidad potencialmente desbalanceadas en enumeraciones completas ordenadas por tamaño.

### Error común: recursión por la izquierda

En las DCGs, el orden de los símbolos importa para la terminación. Si escribes la llamada recursiva **antes** de consumir un terminal:

```prolog
% Incorrecto: recursión por la izquierda
as_mal --> as_mal, "a".
as_mal --> [].
```

Al evaluar `phrase(as_mal, "aa")`, Prolog intentará expandir `as_mal` una y otra vez antes de ver siquiera el primer carácter, provocando un ciclo infinito (o desbordamiento de pila) sin producir ninguna respuesta. Siempre que sea posible, consume al menos un terminal antes de llamar recursivamente al mismo no-terminal, o usa `length/2` junto con acumuladores adecuados.

## Pasar estado declarativo con argumentos y `library(clpz)`

Las DCGs no solo trabajan sobre texto; funcionan sobre **cualquier lista** (de átomos, números o términos). Además, los no-terminales pueden recibir **argumentos** y ejecutar metas Prolog normales encerradas entre llaves `{ ... }`.

Si usamos aritmética relacional de enteros (`library(clpz)` con `#=`), conservamos la bidireccionalidad. Por ejemplo, esta DCG describe los movimientos de un robot en una cuadrícula a partir de `(X0, Y0)` hasta llegar a `(X, Y)`:

```prolog
movimientos(X, Y, X, Y) --> [].
movimientos(X0, Y0, X, Y) -->
    [norte], { Y1 #= Y0 + 1 }, movimientos(X0, Y1, X, Y).
movimientos(X0, Y0, X, Y) -->
    [sur],   { Y1 #= Y0 - 1 }, movimientos(X0, Y1, X, Y).
movimientos(X0, Y0, X, Y) -->
    [este],  { X1 #= X0 + 1 }, movimientos(X1, Y0, X, Y).
movimientos(X0, Y0, X, Y) -->
    [oeste], { X1 #= X0 - 1 }, movimientos(X1, Y0, X, Y).
```

Con esta sola definición puedes **simular** una secuencia de comandos y también **sintetizar** las rutas más cortas hacia una coordenada destino:

```prolog
% Modo directo: dada una lista de comandos, calcula la posición final
?- phrase(movimientos(0, 0, Xf, Yf), [norte, norte, este, sur]).
   Xf = 1, Yf = 1
;  false.

% Modo inverso: dada la posición destino, genera todas las rutas de longitud 2
?- length(Ruta, 2), phrase(movimientos(0, 0, 1, 1), Ruta).
   Ruta = [norte, este]
;  Ruta = [este, norte]
;  false.
```

Si hubiéramos usado `is/2` en lugar de `#=/2`, el modo inverso fallaría con un error de instanciación (`instantiation_error`). Combinar DCGs con `library(clpz)` permite que una sola especificación funcione como intérprete y como generador de soluciones.

## Comparativa rápida

| Consulta | Qué hace | Cuándo conviene usarla |
|---|---|---|
| `phrase(Regla, Lista)` | Comprueba o genera la lista completa que cumple `Regla`. | Validación de cadenas completas y generación en gramáticas simples. |
| `phrase(Regla, Lista, Resto)` | Consume un prefijo que cumple `Regla` y unifica el sobrante en `Resto`. | Cuando una gramática procesa solo el inicio de una entrada o encadenas analizadores. |
| `length(L, N), phrase(Regla, L)` | Fija o enumera el tamaño `N` antes de expandir la DCG. | Enumeración justa en gramáticas infinitas o búsqueda de rutas mínimas. |

## Práctica guiada en terminal (`scryer-prolog`)

Abre tu terminal con `scryer-prolog dcg_ejemplos.pl` y resuelve estos tres experimentos interactivos:

1. **Explora la generación infinita:** ejecuta `?- length(P, 6), phrase(parentesis, P).` y presiona `;` hasta agotar todas las respuestas. ¿Cuántas cadenas válidas de longitud 6 existen? *(Pista: corresponde al tercer número de Catalán.)*
2. **Rutas con obstáculos:** modifica `movimientos//4` para prohibir pasar por la casilla `(1, 0)` agregando una restricción `{ X1 #\= 1 ; Y1 #\= 0 }` (o mediante una relación auxiliar) y vuelve a ejecutar `?- length(Ruta, 2), phrase(movimientos(0, 0, 1, 1), Ruta).`. Comprueba que solo sobreviva `[norte, este]`.
3. **Gramática de números binarios:** escribe una DCG `binario(N)` que acepte cadenas no vacías de `"0"` y `"1"` y calcule su valor entero en `N` usando `library(clpz)`. Prueba tanto `phrase(binario(N), "1011")` como `length(Bs, 3), phrase(binario(5), Bs)`.

### Recurso recomendado

Para profundizar en DCGs, listas de diferencias y programación relacional pura en Scryer Prolog, consulta el capítulo y los videos de Markus Triska en [*The Power of Prolog — Definite Clause Grammars (DCGs)*](https://www.metalevel.at/prolog/dcg).

## Resumen

- Una **DCG** describe listas de forma declarativa usando `-->` y se evalúa siempre con **`phrase/2`** o **`phrase/3`** (nunca invocando manualmente los argumentos ocultos de lista de diferencias).
- En **Scryer Prolog**, las cadenas `"..."` son listas de caracteres, lo que facilita escribir gramáticas limpias y legibles.
- Combinar **`length/2`** antes de **`phrase/2`** permite enumerar de forma justa lenguajes infinitos y encontrar soluciones mínimas.
- Evita la **recursión por la izquierda** y prefiere **`library(clpz)`** dentro de `{ ... }` para mantener la bidireccionalidad de tus gramáticas.
