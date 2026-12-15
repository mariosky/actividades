En C#, un **constructor** es un método especial que se ejecuta automáticamente al crear una instancia de una clase con `new`. Su responsabilidad principal es dejar al objeto en un **estado válido y consistente** desde el primer instante.

## 1. Reglas básicas de un constructor

A diferencia de un método normal, un constructor cumple dos reglas de sintaxis:

1. Tiene **exactamente el mismo nombre** que la clase.
2. **No declara tipo de retorno** (ni siquiera `void`).

```csharp
public class Libro
{
    public string Titulo { get; }
    public int Paginas { get; }

    public Libro(string titulo, int paginas)
    {
        Titulo = titulo;
        Paginas = paginas;
    }
}

var libro = new Libro("Estructuras de Datos", 320);
```

## 2. El constructor por defecto (y cuándo desaparece)

Si **no escribes ningún constructor** en tu clase, el compilador de C# genera automáticamente un **constructor público sin parámetros** que inicializa cada campo con su valor por defecto (`0`, `false`, `null`, etc.).

Sin embargo, en cuanto defines **al menos un constructor propio** (por ejemplo, con parámetros), el compilador **deja de generar** el constructor sin parámetros:

```csharp
public class Punto
{
    public int X { get; }
    public int Y { get; }

    public Punto(int x, int y)
    {
        X = x;
        Y = y;
    }
}

// var p = new Punto();     // Error de compilación: no existe constructor sin parámetros
var origen = new Punto(0, 0); // Correcto
```

Si también necesitas permitir `new Punto()`, debes declararlo explícitamente.

## 3. La palabra clave `this`

Cuando un campo privado y un parámetro del constructor comparten el mismo nombre, usamos `this` para referirnos al miembro de la instancia actual:

```csharp
public class Rectangulo
{
    private double ancho;
    private double alto;

    public Rectangulo(double ancho, double alto)
    {
        this.ancho = ancho;
        this.alto = alto;
    }

    public double Area() => ancho * alto;
}
```

## 4. Validar invariantes desde el constructor

Una de las mayores ventajas de un constructor es evitar que existan objetos "rotos" en memoria (por ejemplo, una cuenta bancaria con saldo negativo o sin titular). Si un dato de entrada viola las reglas del dominio, lanza una excepción estándar de .NET:

- `ArgumentException`: cuando una cadena está vacía o solo tiene espacios (`string.IsNullOrWhiteSpace(...)`).
- `ArgumentOutOfRangeException`: cuando un número está fuera de un rango válido (por ejemplo, negativo).

```csharp
public class Temperatura
{
    public double Celsius { get; }

    public Temperatura(double celsius)
    {
        if (celsius < -273.15)
        {
            throw new ArgumentOutOfRangeException(
                nameof(celsius),
                "La temperatura no puede ser menor al cero absoluto."
            );
        }

        Celsius = celsius;
    }
}
```

Combinar validación en el constructor con propiedades de solo lectura (`get;`) o escritura privada (`get; private set;`) protege el encapsulamiento de toda la clase.

## Resumen

- Un constructor lleva el mismo nombre de la clase y **no tiene tipo de retorno**.
- Si defines cualquier constructor, C# deja de generar el constructor sin parámetros automáticamente.
- Valida argumentos en el constructor para garantizar que ningún objeto nazca en un estado inválido.
