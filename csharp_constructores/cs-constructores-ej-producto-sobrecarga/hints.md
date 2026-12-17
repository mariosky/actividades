## Pista 1 [constructor-principal]: Un solo lugar para validar
Coloca todas las validaciones (`ArgumentException` y `ArgumentOutOfRangeException`) dentro del constructor de 4 parámetros.

## Pista 2 [sobrecargas-encadenadas]: Encadenar en cascada
```csharp
public Producto(string sku, string nombre, decimal precio)
    : this(sku, nombre, precio, 0) { }

public Producto(string sku, string nombre)
    : this(sku, nombre, 0m, 0) { }
```

## Pista 3 [constructor-principal]: Normalización del SKU
Usa `sku.Trim().ToUpperInvariant()` para asegurar un formato consistente independientemente de la configuración regional.
