# Instrucciones

En este ejercicio implementarás un conjunto parcial de rutinas utilitarias para ayudar a una persona desarrolladora a limpiar nombres de identificadores.
En las 5 tareas irás construyendo gradualmente la rutina `Clean`.
Un identificador válido se compone de cero o más letras y guiones bajos.
En todos los casos, se garantiza que la cadena de entrada no es nula.
Si se pasa una cadena vacía a la función `Clean`, debe devolverse una cadena vacía.
Ten en cuenta que quien llame a la rutina `Clean` debería evitar usar un identificador vacío, ya que no tendría utilidad.

## 1. Reemplaza cualquier espacio con guiones bajos

Implementa el método (_estático_) `Identifier.Clean()` para reemplazar cualquier espacio por guiones bajos.
Esto también aplica a los espacios iniciales y finales.

```csharp
Identifier.Clean("my   Id");
// => "my___Id"
```

## 2. Reemplaza caracteres de control con la cadena en mayúsculas "CTRL"

Modifica el método (_estático_) `Identifier.Clean()` para reemplazar caracteres de control con la cadena en mayúsculas `"CTRL"`.

```csharp
Identifier.Clean("my\0Id");
// => "myCTRLId",
```

## 3. Convierte kebab-case a camelCase

Modifica el método (_estático_) `Identifier.Clean()` para convertir texto en kebab-case a camelCase.

```csharp
Identifier.Clean("à-ḃç");
// => "àḂç"
```

## 4. Omite los caracteres que no sean letras

Modifica el método (_estático_) `Identifier.Clean()` para omitir cualquier carácter que no sea una letra.

```csharp
Identifier.Clean("1😀2😀3😀");
// => ""
```

## 5. Omite letras griegas minúsculas

Modifica el método (_estático_) `Identifier.Clean()` para omitir cualquier letra griega en el rango de `'α'` a `'ω'`.

```csharp
Identifier.Clean("MyΟβιεγτFinder");
// => "MyΟFinder"
```
