# Introducción

## Tiempo de vida de recursos

El enfoque de limpieza de recursos usa la interfaz `IDisposable` para señalar que cierto recurso de un objeto, u otro estado del programa, debe liberarse o reiniciarse cuando el objeto ya no sea necesario, y que confiar en el recolector de basura no bastaría para lograr el nivel de control requerido. El método `IDisposable.Dispose()` es el lugar natural para esas operaciones.

Existe otra construcción, el bloque `using`, que permite reunir toda la administración del ciclo de vida del recurso en una sola instrucción desde la perspectiva de quien llama.

```csharp
using (var file = new File("my_secrets"))
{
    file.WriteSecret("xxxxxxx");
}
```

En el ejemplo anterior, los recursos del sistema de archivos asociados con `file` se liberarán cuando se salga del bloque `using`.

Para que este patrón funcione, la variable usada en la instrucción `using` debe ser un tipo por referencia que implemente la interfaz `IDisposable` y debe liberar recursos o restablecer estado en su método `Dispose()`.

C# 8 introduce una refinación del patrón. Una instrucción `using` puede colocarse al inicio de un bloque.

```csharp
using var drawingResource = some_provided_or_new_object;
try
{
    drawingResource.DrawSomething();
}
catch (Exception)
{
    throw;
}
```

Quienes desarrollan en Java quizá reconozcan esto como un análogo del mecanismo de _automatic resource management_ introducido en Java 7.
