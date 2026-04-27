# Introducción

## Miembros con cuerpo de expresión

Muchos tipos de miembros de estructuras y clases, con la principal excepción de los campos, pueden usar la sintaxis de miembros con cuerpo de expresión. Definir un miembro con una expresión suele producir código más conciso y legible que los bloques o sentencias tradicionales.

Los métodos y las propiedades de solo lectura están entre los miembros que pueden definirse con cuerpo de expresión.

```csharp
public int Times3(int input) => input * 3;

public int Interesting => 1729;
```

## Expresiones switch

Una expresión `switch` puede hacer coincidir un valor con un caso dentro de un conjunto de patrones y devolver el valor asociado o ejecutar la acción asociada. La asociación se indica con el símbolo `=>`. Además, cada patrón puede tener una guarda opcional introducida con la palabra clave `when`. La expresión de la guarda debe evaluarse como verdadera para que se seleccione ese brazo del `switch`. Los casos, también conocidos como _switch arms_, se evalúan en orden de aparición y el proceso termina en cuanto se encuentra una coincidencia.

```csharp
double xx = 42d;

string interesting = xx switch
{
    0 => "I suppose zero is interesting",
    3.14 when DateTime.Now.Day == 14 && DateTime.Now.Month == 3 => "Mmm pie!",
    3.14 => "π",
    42 => "a bit of a cliché",
    1729 => "only if you are a pure mathematician",
    _ => "not interesting"
};

// => interesting == "a bit of a cliché"
```

## Condicionales ternarios

Los operadores ternarios permiten definir condiciones `if` dentro de expresiones en lugar de bloques de sentencias. Esto refleja enfoques más funcionales y a menudo hace el código más expresivo y menos propenso a errores.

El operador ternario combina 3 expresiones: una condición, seguida de una expresión que se evalúa y se devuelve si la condición es verdadera, introducida por `?`, y una expresión que se evalúa y se devuelve si la condición es falsa, introducida por `:`.

```csharp
int a = 3, b = 4;
int max = a > b ? a : b;
// => 4
```

## Expresiones throw

Las expresiones `throw` son una alternativa a las sentencias `throw` y, en particular, pueden potenciar el uso de expresiones ternarias y otras expresiones compuestas.

```csharp
string trimmed = str == null ? throw new ArgumentException() : str.Trim();
```
