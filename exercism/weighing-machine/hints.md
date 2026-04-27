# Pistas

## General

- [Properties][docs.microsoft.com-properties]
- [Using Properties][docs.microsoft.com-using-properties]

## 1. Permite que la báscula tenga una precisión

- Necesitas agregar una [propiedad de solo lectura][stackoverflow.com-get-only-properties] para almacenar la precisión.
- Puedes inicializar esa propiedad de solo lectura desde el constructor, y solo desde el constructor.

## 2. Permite establecer el peso en la báscula

- Debes agregar una propiedad con un [campo de respaldo][docs.microsoft.com-properties-with-backing-fields] privado.

## 3. Asegúrate de rechazar pesos negativos

- La palabra clave `value` se usa para referirse al valor que quien llama quiere asignar a la propiedad.
- Agrega [validación][stackoverflow.com-validating-properties] al accesor `set` de `Weight` para lanzar una excepción cuando el valor sea inválido.

## 4. Permite aplicar un ajuste de tara a la báscula

- Debes agregar una [propiedad autoimplementada][docs.microsoft.com-auto-implemented-properties] para el ajuste de tara.

## 5. Asegúrate de que la báscula tenga un ajuste de tara predeterminado

- Puedes inicializar una [propiedad autoimplementada][docs.microsoft.com-auto-implemented-properties] igual que un campo.

## 6. Permite obtener el peso mostrado

- Debes agregar una propiedad de solo lectura en la que se calcule el peso mostrado correcto.

## 7. Muestra correctamente la cadena de DisplayWeight

- Debes [formatear la cadena][stackoverflow.com-format-string] de forma adecuada.

[docs.microsoft.com-properties]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/properties
[docs.microsoft.com-using-properties]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/using-properties
[docs.microsoft.com-properties-with-backing-fields]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/properties#properties-with-backing-fields
[stackoverflow.com-validating-properties]: https://stackoverflow.com/questions/4946227/validating-properties-in-c-sharp
[docs.microsoft.com-auto-implemented-properties]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/auto-implemented-properties
[docs.microsoft.com-properties-and-restricted-access]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/restricting-accessor-accessibility
[stackoverflow.com-get-only-properties]: https://stackoverflow.com/questions/2719699/when-should-use-readonly-and-get-only-properties
[stackoverflow.com-format-string]: https://stackoverflow.com/questions/7108850/variable-decimal-places-in-net-string-formatters
