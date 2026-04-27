# Pistas

## General

## 1. Compra un auto a control remoto nuevo

- [Esta página muestra cómo crear una nueva instancia de una clase][creating-objects].

## 2. Muestra la distancia recorrida

- Lleva el control de la distancia recorrida en un [campo][fields].
- Piensa qué visibilidad debe tener ese campo, es decir, si necesita usarse fuera de la clase.
- Considera usar [interpolación de cadenas][string-interpolation] para formatear la cadena de retorno.

## 3. Muestra el porcentaje de batería

- Lleva el control de la carga inicial de la batería en un [campo][fields].
- Inicializa ese campo con un valor específico que corresponda a la carga inicial esperada.
- Piensa qué visibilidad debe tener ese campo, es decir, si necesita usarse fuera de la clase.
- Considera usar [interpolación de cadenas][string-interpolation] para formatear la cadena de retorno.

## 4. Actualiza los metros recorridos al conducir

- Actualiza el campo que representa la distancia recorrida.

## 5. Actualiza el porcentaje de batería al conducir

- Actualiza el campo que representa el porcentaje de batería.

## 6. Impide conducir cuando la batería está agotada

- Agrega una condición para actualizar distancia y batería solo si la batería todavía no está agotada.
- Agrega una condición para mostrar el mensaje de batería vacía si la batería ya está agotada.

[creating-objects]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/classes#creating-objects
[fields]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/fields
[string-interpolation]: https://christianfindlay.com/2019/10/04/c-string-interpolation/
