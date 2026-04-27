# Pistas

## 1. Describe un personaje

- Modifica los [constructores][constructor-syntax] de las clases `Wizard` y `Warrior` para pasar su tipo de personaje al [constructor de la clase base][instance-constructors].
- Guarda el tipo de personaje como un [campo][fields] en la clase `Character`.
- La clase `Character` hereda implícitamente de `object`, cuyo [método `ToString()` puedes sobrescribir][override-tostring].

## 2. Haz que los personajes no sean vulnerables por defecto

- Implementa el método `Vulnerable()` en la clase `Character` para que siempre devuelva `false`.

## 3. Permite que `Wizard` prepare un hechizo

- Agrega un campo a la clase `Wizard` para indicar si se preparó un hechizo y actualízalo en el método `PrepareSpell()`.
- El hechizo debe iniciar como no preparado.

## 4. Haz que `Wizard` sea vulnerable cuando no haya preparado un hechizo

- Sobrescribe el método `Vulnerable()` en la clase `Wizard` para que un `Wizard` sea vulnerable si no ha preparado un hechizo.

## 5. Calcula los puntos de daño de `Wizard`

- Usa una [sentencia condicional][if-else] para devolver los puntos de daño, tomando en cuenta el valor del campo que indica si el hechizo fue preparado.

## 6. Calcula los puntos de daño de `Warrior`

- Puedes llamar un método sobre la instancia `Character` recibida para determinar si es vulnerable.
- Usa una [sentencia condicional][if-else] para devolver los puntos de daño, tomando en cuenta la vulnerabilidad del objetivo.

[constructor-syntax]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/constructors#constructor-syntax
[instance-constructors]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/instance-constructors
[fields]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/fields
[override-tostring]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/how-to-override-the-tostring-method
[if-else]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/if-else
