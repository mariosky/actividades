# Instrucciones

El país de Hyperia tiene varios problemas. En particular, la inflación está fuera de control. Te trajeron para trabajar por contrato en el banco central.

## 1. Imprime denominaciones de billetes

Para simplificar la administración interna, el banco central dividió cada denominación en dos partes: una _base_, que cambia poco, y un _multiplier_, que es el mismo para todas las denominaciones y puede cambiar cada año, cada semana o incluso cada día.

Cuando se imprimen, las denominaciones en los billetes son el producto de _base_ y _multiplier_.

Cuando se introdujo este sistema, el billete de menor denominación ya era de 10,000,000. La tabla siguiente muestra la situación inicial para las primeras 3 denominaciones. Desde entonces las cosas han empeorado mucho, y no solo cambia el multiplicador: también cambia la base.

| Base    | Multiplier | Denomination |
| ------- | ---------- | ------------ |
| 10,000  | 1,000      | 10,000,000   |
| 50,000  | 1,000      | 50,000,000   |
| 100,000 | 1,000      | 100,000,000  |
| ...     | 1,000      | ...          |

En resumen, esto significa que _denomination_ = _base_ \* _multiplier_.

Implementa el método `CentralBank.DisplayDenomination()` que recibe la base y el multiplicador, y regresa una cadena con su producto (`base * multiplier`). La cadena numérica devuelta no debe estar formateada.

Si la multiplicación causa overflow, entonces debe regresarse la cadena `"*** Too Big ***"`.

```csharp
CentralBank.DisplayDenomination(10000L, 1000L);
// => "10000000"
CentralBank.DisplayDenomination(long.MaxValue / 2, 10000L);
// => "*** Too Big ***"
```

## 2. Muestra el PIB de Hyperia

El banco central usa el mismo enfoque de multiplicadores para registrar internamente el PIB. Las estadísticas se registran en una denominación base y luego se escalan usando el multiplicador.

Implementa el método `CentralBank.DisplayGDP()` que recibe el PIB base y el multiplicador actual, y regresa el PIB como cadena.

Si el PIB no puede calcularse, entonces debe regresarse `"*** Too Big ***"`.

```csharp
CentralBank.DisplayGDP(555f, 10000f);
// => "5550000"
CentralBank.DisplayGDP(float.MaxValue / 2, 10000f);
// => "*** Too Big ***"
```

## 3. Muestra el salario de la economista en jefe

Tu jefa en el banco quiere asegurarse de que no haya problemas a la hora de pagar la nómina.

Implementa el método `CentralBank.DisplayChiefEconomistSalary()` que recibe un salario expresado en unidades base, como arriba, junto con un multiplicador, y regresa una cadena con el producto.

Si el salario no puede calcularse, entonces debe regresarse `"*** Much Too Big ***"`.

```csharp
CentralBank.DisplayChiefEconomistSalary(555000m, 10000m);
// => "5550000000"
CentralBank.DisplayChiefEconomistSalary(555000m, decimal.MaxValue / 2L);
// => "*** Much Too Big ***"
```
