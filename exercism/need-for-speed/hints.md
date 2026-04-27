# Pistas

## 1. Crea un auto a control remoto

- [Define un constructor][constructor-syntax] que tenga dos parámetros `int`.
- Guarda esos dos parámetros como [fields][fields] para acceder a ellos desde los métodos de la clase.

## 2. Crea una pista de carreras

- [Define un constructor][constructor-syntax] que tenga un parámetro `int`.
- Guarda ese parámetro como un [field][fields] para acceder a él desde el método de la clase.

## 3. Conduce el auto

- Agrega un [field][fields] para llevar el registro de la distancia recorrida.
- Suma la velocidad del auto al [field][fields] que lleva el registro de la distancia recorrida.

## 4. Revisa si la batería está agotada

- Agrega un [field][fields] para llevar el registro del porcentaje restante de batería, que comienza en 100%.
- Resta el consumo de batería del auto al [field][fields] que lleva el porcentaje restante.
- No actualices la distancia recorrida si la batería está agotada.
- Recuerda que si la carga de la batería es menor que el porcentaje de consumo, se considera agotada.

## 5. Crea el auto a control remoto Nitro

- [Instancia][instance-constructors] un `RemoteControlCar` con los argumentos correctos.

## 6. Revisa si un auto a control remoto puede terminar una carrera

- Lo más probable es que convenga resolver esto [conduciendo el auto repetidamente][while].
- Recuerda que el auto tiene un método para recuperar la distancia recorrida.
- Considera qué debe pasar si la batería se agota antes de llegar a la meta.

[constructor-syntax]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/constructors#constructor-syntax
[instance-constructors]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/instance-constructors
[while]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/while
[fields]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/fields
