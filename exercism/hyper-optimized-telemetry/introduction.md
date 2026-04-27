# Introducción

## Números enteros

C#, como muchos lenguajes estáticamente tipados, ofrece varios tipos que representan enteros, cada uno con su propio rango de valores. En el extremo inferior, el tipo `sbyte` tiene valor mínimo -128 y máximo 127. Como ocurre con todos los tipos enteros, esos valores están disponibles como `<type>.MinValue` y `<type>.MaxValue`. En el extremo superior, el tipo `long` tiene un valor mínimo de -9,223,372,036,854,775,808 y un máximo de 9,223,372,036,854,775,807. Entre ambos se encuentran `short` e `int`.

Los rangos están determinados por el ancho de almacenamiento asignado por el sistema. Por ejemplo, un `byte` usa 8 bits y un `long` usa 64 bits.

Cada uno de los tipos anteriores tiene un equivalente sin signo: `sbyte`/`byte`, `short`/`ushort`, `int`/`uint` y `long`/`ulong`. En todos los casos, el rango va de 0 hasta el doble del máximo positivo del tipo con signo más 1.

| Type   | Width  | Minimum                    | Maximum                     |
| ------ | ------ | -------------------------- | --------------------------- |
| sbyte  | 8 bit  | -128                       | +127                        |
| short  | 16 bit | -32_768                    | +32_767                     |
| int    | 32 bit | -2_147_483_648             | +2_147_483_647              |
| long   | 64 bit | -9_223_372_036_854_775_808 | +9_223_372_036_854_775_807  |
| byte   | 8 bit  | 0                          | +255                        |
| ushort | 16 bit | 0                          | +65_535                     |
| uint   | 32 bit | 0                          | +4_294_967_295              |
| ulong  | 64 bit | 0                          | +18_446_744_073_709_551_615 |

Una variable o expresión de un tipo puede convertirse con facilidad a otro. Por ejemplo, en una asignación, si el tipo del valor que se está asignando garantiza que el valor estará dentro del rango del tipo de destino, entonces basta con una asignación simple:

```csharp
uint ui = uint.MaxValue;
ulong ul = ui;    // no problem
```

En cambio, si el rango del tipo de origen no es subconjunto del rango del tipo destino, entonces se requiere un cast usando `()`, incluso si el valor particular sí cabe en el rango del destino:

```csharp
short s = 42;
uint ui = (uint)s;
```

### Conversión de bits

La clase `BitConverter` ofrece una forma conveniente de convertir tipos enteros hacia y desde arreglos de bytes.
