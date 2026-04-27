# Instrucciones

En este ejercicio modelarás una báscula que usa kilogramos como unidad.

Tienes 6 tareas, y cada una requiere implementar una o más propiedades:

## 1. Permite que la báscula tenga una precisión

Para atender distintas necesidades, permitimos que cada báscula se personalice con una precisión, es decir, la cantidad de dígitos después del separador decimal.
Implementa la clase `WeighingMachine` para que tenga una propiedad `Precision` de solo lectura, establecida a partir del argumento `precision` del constructor:

```csharp
var wm = new WeighingMachine(precision: 3);

//  => wm.Precision == 3
```

## 2. Permite establecer el peso en la báscula

Implementa la propiedad `WeighingMachine.Weight` para permitir consultar y asignar el peso:

```csharp
var wm = new WeighingMachine(precision: 3);
wm.Weight = 60.5;

//  => wm.Weight == 60.5
```

## 3. Asegúrate de rechazar pesos negativos

Claramente, una persona no puede tener un peso negativo.
Agrega validación a la propiedad `WeighingMachine.Weight` para lanzar una `ArgumentOutOfRangeException` cuando se intente asignar un peso negativo:

```csharp
var wm = new WeighingMachine(precision: 3);
wm.Weight = -10; // Throws an ArgumentOutOfRangeException
```

## 4. Permite aplicar un ajuste de tara a la báscula

El ajuste de tara puede ser cualquier valor, incluso uno negativo o uno que haga que el peso mostrado sea negativo.
Implementa la propiedad `WeighingMachine.TareAdjustment` para permitir asignar el ajuste de tara:

```csharp
var wm = new WeighingMachine(precision: 3);
wm.TareAdjustment = -10.6;

// => wm.TareAdjustment == -10.6
```

## 5. Asegúrate de que la báscula tenga un ajuste de tara predeterminado

Después de varias pruebas, parece que debido a un problema de fabricación todas las básculas tienden a sobreestimar el peso por `5`.
Cambia la propiedad `WeighingMachine.TareAdjustment` para que tenga `5` como valor predeterminado.

```csharp
var wm = new WeighingMachine(precision: 3);

// => wm.TareAdjustment == 5.0
```

## 6. Permite obtener el peso mostrado

Implementa la propiedad `WeighingMachine.DisplayWeight`, que debe devolver una cadena con el peso después del ajuste de tara, usando la precisión correcta y agregando la unidad.
Ten en cuenta lo siguiente:
``` display-weight = input-weight - tare-adjustment ```

```csharp
var wm = new WeighingMachine(precision: 3);
wm.Weight = 60.567;
wm.TareAdjustment = 10;

// => wm.DisplayWeight == "50.567 kg"
```
