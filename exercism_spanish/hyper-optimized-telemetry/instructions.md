# Instrucciones

El trabajo continúa en el proyecto del auto a control remoto. El ancho de banda del sistema de telemetría es muy limitado, así que te pidieron implementar un protocolo de mensajes para comunicar datos de telemetría.

Los datos se transmiten en un buffer, es decir, un arreglo de bytes. Cuando se envían enteros, el tamaño del buffer se reduce usando el protocolo descrito abajo.

Cada valor debe representarse con el tipo entero más pequeño posible. Los tipos `byte` y `sbyte` no se incluyen, porque el ahorro sería trivial:

| From                       | To                        | Type     |
| -------------------------- | ------------------------- | -------- |
| 4_294_967_296              | 9_223_372_036_854_775_807 | `long`   |
| 2_147_483_648              | 4_294_967_295             | `uint`   |
| 65_536                     | 2_147_483_647             | `int`    |
| 0                          | 65_535                    | `ushort` |
| -32_768                    | -1                        | `short`  |
| -2_147_483_648             | -32_769                   | `int`    |
| -9_223_372_036_854_775_808 | -2_147_483_649            | `long`   |

El valor debe convertirse al número apropiado de bytes según el tipo que le corresponda. El buffer completo contiene un byte que indica cuántos bytes adicionales hay en el buffer, llamado _prefix byte_, seguido por los bytes que contienen al entero, llamados _payload bytes_.

Algunos tipos usan el mismo número de bytes, por ejemplo `uint` e `int`. Normalmente tendrían el mismo _prefix byte_, pero eso complicaría la decodificación. Para evitarlo, el protocolo introduce un pequeño truco: para los tipos con signo, el valor del _prefix byte_ es `256` menos el número de bytes adicionales del buffer.

En la comunicación solo se enviarán el prefix byte y la cantidad de bytes siguientes indicada por ese prefix. Internamente, tanto al enviar como al recibir, se usa un buffer de 9 bytes, rellenado con ceros al final cuando haga falta.

## 1. Codifica un valor entero listo para enviarse

Implementa el método estático `TelemetryBuffer.ToBuffer()` para codificar en un buffer el valor que recibe como parámetro.

```csharp
// Type: ushort, bytes: 2, signed: no, prefix byte: 2
TelemetryBuffer.ToBuffer(5)
// => {0x2, 0x5, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0 };

// Type: int, bytes: 4, signed: yes, prefix byte: 256 - 4
TelemetryBuffer.ToBuffer(Int32.MaxValue)
// => {0xfc, 0xff, 0xff, 0xff, 0x7f, 0x0, 0x0, 0x0, 0x0 };
```

## 2. Decodifica un buffer recibido

Implementa el método estático `TelemetryBuffer.FromBuffer()` para decodificar el buffer recibido y regresar el valor en forma de `long`.

```csharp
TelemetryBuffer.FromBuffer(new byte[] {0xfc, 0xff, 0xff, 0xff, 0x7f, 0x0, 0x0, 0x0, 0x0 })
// => 2147483647
```

Si el prefix byte tiene un valor inesperado, entonces debe regresarse `0`.
