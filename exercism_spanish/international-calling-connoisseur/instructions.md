# Instrucciones

En este ejercicio vas a escribir código para llevar el control de claves telefónicas internacionales usando un diccionario.

El diccionario usa enteros como llaves, es decir, la clave telefónica, y cadenas como valores, es decir, el nombre del país.

Tienes 9 tareas relacionadas con la clase estática `DialingCodes`.

## 1. Crea un diccionario nuevo

Implementa el método estático `DialingCodes.GetEmptyDictionary()` que regresa un diccionario vacío.

```csharp
DialingCodes.GetEmptyDictionary();
// => empty dictionary
```

## 2. Crea un diccionario precargado

Existe un diccionario precargado que contiene estas 3 claves telefónicas: `"United States of America"` con código 1, `"Brazil"` con código 55 e `"India"` con código 91. Implementa el método estático `DialingCodes.GetExistingDictionary()` para regresarlo:

```csharp
DialingCodes.GetExistingDictionary();
// => 1 => "United States of America", 55 => "Brazil", 91 => "India"
```

## 3. Agrega un país a un diccionario vacío

Implementa el método estático `DialingCodes.AddCountryToEmptyDictionary()` que crea un diccionario y le agrega una clave telefónica junto con el nombre del país correspondiente.

```csharp
DialingCodes.AddCountryToEmptyDictionary(44, "United Kingdom");
// => 44 => "United Kingdom"
```

## 4. Agrega un país a un diccionario existente

Implementa el método estático `DialingCodes.AddCountryToExistingDictionary()` que agrega una clave telefónica y el nombre del país a un diccionario no vacío.

```csharp
DialingCodes.AddCountryToExistingDictionary(DialingCodes.GetExistingDictionary(),
  44, "United Kingdom");
// => 1 => "United States of America", 44 => "United Kingdom", 55 => "Brazil", 91 => "India"
```

## 5. Obtén el país que corresponde a una clave telefónica

Implementa el método estático `DialingCodes.GetCountryNameFromDictionary()` que recibe una clave telefónica y regresa el nombre del país correspondiente. Si la clave no está en el diccionario, debe regresar una cadena vacía.

```csharp
DialingCodes.GetCountryNameFromDictionary(
  DialingCodes.GetExistingDictionary(), 55);
// => "Brazil"

DialingCodes.GetCountryNameFromDictionary(
  DialingCodes.GetExistingDictionary(), 999);
// => string.Empty
```

## 6. Revisa que una clave exista en el diccionario

Implementa el método estático `DialingCodes.CheckCodeExists()` para revisar si una clave telefónica existe en el diccionario.

```csharp
DialingCodes.CheckCodeExists(DialingCodes.GetExistingDictionary(), 55);
// => true
```

## 7. Actualiza el nombre de un país

Implementa el método estático `DialingCodes.UpdateDictionary()` que recibe una clave telefónica y reemplaza en el diccionario el nombre del país correspondiente por el nombre recibido como parámetro. Si la clave no existe en el diccionario, entonces el diccionario debe quedarse sin cambios.

```csharp
DialingCodes.UpdateDictionary(
  DialingCodes.GetExistingDictionary(), 1, "Les États-Unis");
// => 1 => "Les États-Unis", 55 => "Brazil", 91 => "India"

DialingCodes.UpdateDictionary(
  DialingCodes.GetExistingDictionary(), 999, "Newlands");
// 1 => "United States of America", 55 => "Brazil", 91 => "India"
```

## 8. Elimina un país del diccionario

Implementa el método estático `DialingCodes.RemoveCountryFromDictionary()` que recibe una clave telefónica y elimina del diccionario el registro correspondiente, es decir, la clave y el nombre del país.

```csharp
DialingCodes.RemoveCountryFromDictionary(
  DialingCodes.GetExistingDictionary(), 91);
// => 1 => "United States of America", 55 => "Brazil"
```

## 9. Encuentra el país con el nombre más largo

Implementa el método estático `DialingCodes.FindLongestCountryName()` que regresa el nombre del país con el nombre más largo almacenado en el diccionario.

```csharp
DialingCodes.FindLongestCountryName(
  DialingCodes.GetExistingDictionary());
// => "United States of America"
```
