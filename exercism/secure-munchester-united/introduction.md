# Introducción

## Conversión de tipos

El casting y la conversión de tipos son distintas formas de cambiar una expresión de un tipo de dato a otro.

Una expresión puede convertirse a otro tipo con el operador de cast `(<type>)`.

```csharp
long l = 1000L;
int i = (int)l;

object o = new Random();
Random r = (Random)o;
```

Si los tipos no son compatibles, se lanza una instancia de `InvalidCastException`. En el caso de números, esto indica que el tipo de destino no puede representar el valor convertido. En el caso de clases, uno de los tipos debe derivar del otro.

Una alternativa al _casting_ es la _conversión de tipos_ usando el operador `is`. Esto suele aplicarse a tipos por referencia y tipos anulables.

```csharp
object o = new Random();
if (o is Random rand)
{
    int ii = rand.Next();
    // ahora haz algo aleatorio
}
```

Si necesitas detectar el tipo exacto de un objeto, `is` puede ser demasiado permisivo, porque devuelve `true` para una clase y para cualquier clase o interfaz de la que derive directa o indirectamente. En ese caso, la solución es usar `typeof` y `Object.GetType()`.

```csharp
object o = new List<int>();

o is ICollection<int> // true
o.GetType() == typeof(ICollection<int>) // false
o is List<int> // true
o.GetType() == typeof(List<int>) // true
```
