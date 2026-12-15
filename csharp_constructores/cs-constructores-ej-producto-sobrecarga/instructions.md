Un sistema de inventario necesita registrar productos con distintos niveles de detalle al momento de crearlos. Implementa la clase `Producto` usando **sobrecarga y encadenamiento de constructores con `: this(...)`**.

## 1. Constructor principal

Implementa `Producto(string sku, string nombre, decimal precio, int stock)`:

- Si `sku` o `nombre` son nulos, vacíos o solo espacios, lanza `ArgumentException`.
- Si `precio < 0m` o `stock < 0`, lanza `ArgumentOutOfRangeException`.
- Normaliza `Sku` en mayúsculas y sin espacios alrededor (`sku.Trim().ToUpperInvariant()`), y `Nombre` con `nombre.Trim()`.

```csharp
var p = new Producto(" kb-01 ", "Teclado Mecánico", 850m, 4);
// p.Sku    -> "KB-01"
// p.Nombre -> "Teclado Mecánico"
// p.Precio -> 850m
// p.Stock  -> 4
```

## 2. Sobrecargas encadenadas

Implementa dos sobrecargas usando `: this(...)`:

- `Producto(string sku, string nombre, decimal precio)` → asigna `stock = 0`.
- `Producto(string sku, string nombre)` → asigna `precio = 0m` y `stock = 0`.

```csharp
var sinStock = new Producto("ms-02", "Mouse", 250m); // Stock == 0
var borrador = new Producto("hd-03", "SSD 1TB");     // Precio == 0m, Stock == 0
```

## 3. Valor en inventario

Implementa `ValorInventario()` para devolver `Precio * Stock` como `decimal`.

```csharp
p.ValorInventario(); // 3400m
```
