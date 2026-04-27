# Instrucciones

En este ejercicio escribirás código para imprimir gafetes con nombre para personal de fábrica.

## 1. Imprime un gafete para una persona empleada

Las personas empleadas tienen un ID, nombre y nombre de departamento. Las etiquetas de los gafetes se formatean así: `"[id] - name - DEPARTMENT"`. Implementa el método (_estático_) `Badge.Print()` para devolver la etiqueta del gafete:

```csharp
Badge.Print(734, "Ernest Johnny Payne", "Strategic Communication");
// => "[734] - Ernest Johnny Payne - STRATEGIC COMMUNICATION"
```

Ten en cuenta que el departamento debe mostrarse en mayúsculas en la etiqueta.

## 2. Imprime un gafete para una persona empleada nueva

Debido a una peculiaridad del sistema, las personas nuevas a veces todavía no tienen ID cuando empiezan a trabajar en la fábrica. Como el gafete es obligatorio, recibirán uno temporal sin el prefijo del ID. Modifica el método (_estático_) `Badge.Print()` para soportar estos casos:

```csharp
Badge.Print(id: null, "Jane Johnson", "Procurement");
// => "Jane Johnson - PROCUREMENT"
```

## 3. Imprime un gafete para la persona dueña

Incluso la persona dueña de la fábrica debe usar gafete en todo momento. Sin embargo, no tiene departamento. En este caso, la etiqueta debe mostrar `"OWNER"` en lugar del nombre del departamento. Modifica el método (_estático_) `Badge.Print()` para imprimir una etiqueta para la persona dueña:

```csharp
Badge.Print(254, "Charlotte Hale", department: null);
// => "[254] - Charlotte Hale - OWNER"
```

Ten en cuenta que también es posible que la persona dueña sea una persona empleada nueva:

```csharp
Badge.Print(id: null, "Charlotte Hale", department: null);
// => "Charlotte Hale - OWNER"
```
