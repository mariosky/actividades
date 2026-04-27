# Introducción

## Cadenas

En C#, un `string` es un objeto que representa texto inmutable como una secuencia de caracteres Unicode, por ejemplo letras, dígitos o signos de puntuación. Las comillas dobles se usan para definir una instancia de `string`:

```csharp
string fruit = "Apple";
```

### Métodos

Las cadenas se manipulan llamando los [métodos integrados][docs-string-methods] del tipo `string`.
Por ejemplo, para quitar espacios en blanco de una cadena, puedes usar el [método Trim][tutorial-docs.microsoft.com-trim-white-space] así:

```csharp
string name = " Jane "
name.Trim()
// => "Jane"
```

Una vez construida una cadena, su valor ya no puede cambiar.
Cualquier método que parezca modificarla en realidad regresa una nueva cadena.

### Concatenación

Varias cadenas pueden concatenarse, es decir, sumarse. La forma más simple de hacerlo es usando el operador `+`.

```csharp
string name = "Jane";
"Hello " + name + "!";
// => "Hello Jane!"
```

### Formateo

Para cualquier formateo de cadenas más complejo que una concatenación simple, se prefiere la interpolación. Para usarla, antepone el símbolo de dólar (`$`) a la cadena. Después puedes usar llaves (`{}`) para acceder a variables dentro de ella.

```csharp
string name = "Jane";
$"Hello {name}!";
// => "Hello Jane!"
```

[docs-string-methods]: https://docs.microsoft.com/en-us/dotnet/api/system.string
[tutorial-docs.microsoft.com-trim-white-space]: https://docs.microsoft.com/en-us/dotnet/csharp/how-to/modify-string-contents#trim-white-space
