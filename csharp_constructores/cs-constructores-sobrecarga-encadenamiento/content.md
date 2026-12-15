Una clase puede ofrecer varias formas de construirse según los datos disponibles en cada momento. En C#, esto se logra mediante **sobrecarga** y **encadenamiento** de constructores.

## 1. Sobrecarga de constructores (*overloading*)

Una clase puede tener múltiples constructores siempre que sus **listas de parámetros** sean distintas (en cantidad o en tipos):

```csharp
public class Usuario
{
    public string Nombre { get; }
    public string Rol { get; }

    public Usuario(string nombre, string rol)
    {
        if (string.IsNullOrWhiteSpace(nombre))
            throw new ArgumentException("El nombre es obligatorio.", nameof(nombre));
        if (string.IsNullOrWhiteSpace(rol))
            throw new ArgumentException("El rol es obligatorio.", nameof(rol));

        Nombre = nombre;
        Rol = rol;
    }

    public Usuario(string nombre) : this(nombre, "Estudiante")
    {
    }
}
```

## 2. Encadenamiento con `: this(...)`

Observa la sintaxis `: this(nombre, "Estudiante")` en el ejemplo anterior. En lugar de copiar y pegar validaciones en cada sobrecarga, los constructores "secundarios" delegan al **constructor principal** (el más completo):

- **Orden de ejecución:** primero se ejecuta el constructor invocado por `: this(...)` y después el cuerpo del constructor que delegó (que a menudo queda vacío).
- **Ventaja clave:** si mañana cambia una regla de validación, solo la actualizas en un solo lugar.

| Enfoque | Riesgo | Recomendación |
|---|---|---|
| Repetir validaciones en cada constructor | Reglas inconsistentes al modificar la clase | Evitar |
| Delegar con `: this(...)` a un constructor principal | Ninguno; fuente única de verdad | Preferido |

## 3. Constructores y herencia: `: base(...)`

Los constructores **no se heredan**. Cuando una clase derivada hereda de una clase base, la parte base debe inicializarse **antes** que la parte derivada usando `: base(...)`:

```csharp
public class Empleado
{
    public string Nombre { get; }

    public Empleado(string nombre)
    {
        if (string.IsNullOrWhiteSpace(nombre))
            throw new ArgumentException("El nombre es obligatorio.", nameof(nombre));
        Nombre = nombre;
    }
}

public class Desarrollador : Empleado
{
    public string Lenguaje { get; }

    public Desarrollador(string nombre, string lenguaje) : base(nombre)
    {
        Lenguaje = lenguaje;
    }

    public Desarrollador(string nombre) : this(nombre, "C#")
    {
    }
}
```

Fíjate en cómo se combinan ambos mecanismos:

1. `new Desarrollador("Ana")` llama a `Desarrollador(string, string)` vía `: this(...)`.
2. Ese constructor llama a `Empleado(string)` vía `: base(...)`.
3. Primero se valida y asigna `Nombre` en `Empleado`, y luego `Lenguaje` en `Desarrollador`.

## 4. Nota moderna: *Primary Constructors* (C# 12+)

En versiones recientes de C# (C# 12 / .NET 8 en adelante) también existe una sintaxis abreviada llamada **constructor primario** en la cabecera de la clase:

```csharp
public class Coordenada(double x, double y)
{
    public double X { get; } = x;
    public double Y { get; } = y;
}
```

Es muy práctica para clases simples, aunque cuando necesitas validaciones claras y varias sobrecargas, los constructores tradicionales siguen siendo muy legibles y fáciles de depurar.

## Resumen

- Usa **sobrecarga** para dar opciones cómodas de creación con valores por defecto.
- Usa **`: this(...)`** para centralizar toda la validación en un único constructor principal.
- En herencia, usa **`: base(...)`** para inicializar primero la clase padre.
