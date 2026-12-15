El verdadero poder del *pattern matching* en Elixir aparece cuando lo usas en las **cabezas de función** y en expresiones `case`. En lugar de escribir bloques largos de `if/else`, declaras una cláusula por cada forma que pueden tener los datos.

## 1. Múltiples cláusulas de función (el orden importa)

Elixir evalúa las cláusulas de una función **de arriba hacia abajo** y ejecuta la **primera** cuyo patrón coincida:

```elixir
defmodule Saludo do
  def mensaje(:admin), do: "Bienvenido, administrador"
  def mensaje(:invitado), do: "Acceso de solo lectura"
  def mensaje(rol), do: "Rol conectado: #{rol}"
end
```

Si pusieras `def mensaje(rol)` al principio, atraparía **todos** los casos y las cláusulas siguientes nunca se ejecutarían (el compilador te avisará con un *warning*).

## 2. Guardas con `when`

Cuando la forma del dato no basta y necesitas una condición adicional (como `n > 0` o `rem(n, 2) == 0`), agrega una **guarda `when`**:

```elixir
defmodule Clasificador do
  def signo(n) when n > 0, do: :positivo
  def signo(0), do: :cero
  def signo(n) when n < 0, do: :negativo
end
```

Las guardas solo permiten expresiones puras y rápidas (comparaciones, operadores booleanos `and`/`or`/`not`, aritmética, `rem/2`, `is_integer/1`, `is_list/1`, etc.).

## 3. Pattern matching parcial en mapas

Un patrón de mapa en Elixir solo exige que existan las claves indicadas; el mapa real puede tener más campos y seguirá coincidiendo:

```elixir
defmodule Acceso do
  def permitir?(%{activo: false}), do: false
  def permitir?(%{activo: true, rol: :admin}), do: true
  def permitir?(%{activo: true, edad: edad}) when edad >= 18, do: true
  def permitir?(_usuario), do: false
end
```

Además, puedes ligar tanto campos internos como el mapa completo al mismo tiempo:

```elixir
def activar(%{activo: false} = usuario) do
  %{usuario | activo: true}
end
```

## 4. Recursión estructural sobre listas

Combinando `[]` (caso base) y `[cabeza | cola]` (caso recursivo) en cláusulas de función, procesas listas sin ciclos mutables:

```elixir
defmodule Matematicas do
  def sumar([]), do: 0
  def sumar([cabeza | cola]), do: cabeza + sumar(cola)
end
```

Con guardas puedes filtrar directamente en las cláusulas:

```elixir
defmodule Filtro do
  def contar_positivos([]), do: 0
  def contar_positivos([h | t]) when h > 0, do: 1 + contar_positivos(t)
  def contar_positivos([_ | t]), do: contar_positivos(t)
end
```

## Resumen

- Escribe las cláusulas de función **de la más específica a la más general**.
- Usa `when` para condiciones que no pueden expresarse solo por forma.
- Los mapas permiten *pattern matching* parcial (`%{clave: valor}`) y las listas se recorren de forma natural con `[]` y `[h | t]`.
