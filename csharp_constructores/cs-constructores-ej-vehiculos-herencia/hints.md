## Pista 1: Invocar primero a `base(...)`
En `AutoElectrico`, el constructor principal delega la validación de `marca`, `modelo` y `anio` a `Vehiculo`:
```csharp
public AutoElectrico(string marca, string modelo, int anio, int autonomiaKm)
    : base(marca, modelo, anio)
{
    if (autonomiaKm <= 0)
        throw new ArgumentOutOfRangeException(nameof(autonomiaKm), "La autonomía debe ser positiva.");
    AutonomiaKm = autonomiaKm;
}
```

## Pista 2: Encadenar la sobrecarga con `: this(...)`
```csharp
public AutoElectrico(string marca, string modelo, int anio)
    : this(marca, modelo, anio, 400)
{
}
```

## Pista 3: Reutilizar `base.Descripcion()`
En `AutoElectrico.Descripcion()`, llama a `base.Descripcion()` y agrega `$" - {AutonomiaKm} km"`.
