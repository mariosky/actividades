# Pistas

## 1. Obtén los permisos predeterminados de un tipo de cuenta

- Define el enum `Permission` con valores para los permisos `None`, `Read`, `Write` y `Delete`.
- Usar banderas en el enum te permite aplicar operaciones bit a bit directamente sobre `Permission`; revisa [`Flags` en enums][docs-enum-flags].
- El miembro `All` puede definirse como una combinación de `Read`, `Write` y `Delete`.
- Define el enum `AccountType` con valores para `Guest`, `User` y `Moderator`.
- Para manejar cada tipo de cuenta podrías usar `if`, pero la instrucción [`switch`][docs.microsoft.com-switch-keyword] también es una muy buena opción.
- Combinar banderas implica establecer un bit específico en `1` usando uno de los [operadores bit a bit][docs.microsoft.com-bitwise-and-shift-operators].

## 2. Otorga un permiso

- Combinar banderas implica establecer un bit específico en `1` usando uno de los [operadores bit a bit][docs.microsoft.com-bitwise-and-shift-operators].

## 3. Revoca un permiso

- Quitar una bandera implica establecer un bit específico en `0` usando una combinación de dos [operadores bit a bit][docs.microsoft.com-bitwise-and-shift-operators].

## 4. Verifica un permiso

- Puedes verificar un permiso revisando el resultado de aplicar uno de los [operadores bit a bit][docs.microsoft.com-bitwise-and-shift-operators].

[docs.microsoft.com-bitwise-and-shift-operators]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/operators/bitwise-and-shift-operators
[docs.microsoft.com-switch-keyword]: https://docs.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/switch
[docs-enum-flags]: https://docs.microsoft.com/en-us/dotnet/api/system.flagsattribute
