Implementa una jerarquía pequeña de vehículos (`Vehiculo` y `AutoElectrico`) aplicando encadenamiento de constructores con `: base(...)` y `: this(...)`.

## 1. Clase base `Vehiculo`

Implementa `Vehiculo(string marca, string modelo, int anio)`:

- Si `marca` o `modelo` son nulos, vacíos o solo espacios, lanza `ArgumentException`.
- Si `anio < 1886` (año del primer automóvil patentado), lanza `ArgumentOutOfRangeException`.
- Guarda `Marca` y `Modelo` sin espacios externos (`Trim()`), y `Anio`.
- Implementa `public virtual string Descripcion()` para devolver `$"{Marca} {Modelo} ({Anio})"`.

```csharp
var v = new Vehiculo("Toyota", "Corolla", 2024);
v.Descripcion(); // "Toyota Corolla (2024)"
```

## 2. Clase derivada `AutoElectrico : Vehiculo`

Implementa `AutoElectrico` heredando de `Vehiculo`:

- Constructor principal: `AutoElectrico(string marca, string modelo, int anio, int autonomiaKm) : base(marca, modelo, anio)`
  - Si `autonomiaKm <= 0`, lanza `ArgumentOutOfRangeException`.
  - Asigna `AutonomiaKm = autonomiaKm`.
- Sobrecarga con autonomía estándar de `400` km:
  - `AutoElectrico(string marca, string modelo, int anio) : this(marca, modelo, anio, 400)`
- Sobrescribe `public override string Descripcion()` para devolver:
  - `$"{base.Descripcion()} - {AutonomiaKm} km"`

```csharp
var ev = new AutoElectrico("BYD", "Dolphin", 2026);
ev.Descripcion(); // "BYD Dolphin (2026) - 400 km"
```
