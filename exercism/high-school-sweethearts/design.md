# Diseño

## Objetivos de aprendizaje

- Saber cómo usar el método `ToString()` para convertir cualquier objeto a `string`.
- Saber cómo usar interpolación de cadenas con valores de cualquier tipo.
- Saber cómo usar formatos predeterminados para convertir a salidas estándar.
- Saber cómo usar cadenas de formato personalizadas para convertir a salidas específicas.
- Saber que `string.Format` es la base de la interpolación de cadenas.
- Conocer el tipo `StringBuilder` y cuándo conviene usarlo.
- Saber que la interpolación de cadenas puede interpolar cualquier expresión.

## Fuera de alcance

`IFormatProvider`, `ICustomFormatter`

## Conceptos

- `string-formatting`: saber cómo usar `ToString()` para convertir cualquier objeto a `string`; saber cómo usar interpolación de cadenas con valores de cualquier tipo; saber cómo usar formatos predeterminados y personalizados; saber que `string.Format` es la base de la interpolación; saber que se puede interpolar cualquier expresión.
- `verbatim-strings`: conocer la sintaxis de las cadenas verbatim.
- `interpolation`: conocer la sintaxis de las cadenas interpoladas y cuándo conviene usarlas.

## Prerrequisitos

- `strings`: strings will be formatted.
- `inheritance`: knowing that each class derives from `object` and thus has built-in methods.
- `const-readonly`
- `time`: for use of `CultureInfo`.
- `varargs`: for the common overload of `public static string Format (string format, params object[] args);`
- `string-builder`: know of the `StringBuilder` type and when to use it
