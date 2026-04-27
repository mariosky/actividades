# Instrucciones

En este ejercicio escribirás código para llevar registro de una lista de lenguajes de programación que quieres aprender en Exercism.

Tienes nueve tareas y todas implican trabajar con listas.

## 1. Crea una lista nueva

Para llevar registro de los lenguajes que quieres aprender, necesitas crear una lista nueva.

Implementa el método estático `Languages.NewList()` que devuelve una lista nueva y vacía.

```csharp
Languages.NewList()
// => lista vacía
```

## 2. Define una lista existente

Por ahora, tienes una hoja donde anotaste los lenguajes que quieres aprender: C#, Clojure y Elm.

Implementa el método estático `Languages.GetExistingLanguages()` para devolver esa lista.

```csharp
Languages.GetExistingLanguages();
// => {"C#", "Clojure", "Elm"}
```

## 3. Agrega un lenguaje nuevo a una lista

Mientras exploras Exercism y encuentras lenguajes más interesantes, quieres agregarlos a tu lista.

Implementa la función estática `Languages.AddLanguage()` para agregar un lenguaje nuevo al final de la lista.

```csharp
Languages.AddLanguage(Languages.GetExistingLanguages(), "VBA");
// => {"C#", "Clojure", "Elm", "VBA"}
```

## 4. Cuenta los lenguajes de la lista

Contar los lenguajes uno por uno es poco práctico.

Implementa el método estático `Languages.CountLanguages()` para contar cuántos lenguajes hay en tu lista.

```csharp
Languages.CountLanguages(Languages.GetExistingLanguages())
// => 3
```

## 5. Comprueba si un lenguaje está en la lista

Implementa el método estático `Languages.HasLanguage()` para comprobar si un lenguaje está presente.

```csharp
Languages.HasLanguage(Languages.GetExistingLanguages(), "Elm")
// => true
```

## 6. Invierte la lista

En algún momento te das cuenta de que tu lista en realidad está al revés.

Implementa el método estático `Languages.ReverseList()` para invertir tu lista.

```csharp
Languages.ReverseList(Languages.GetExistingLanguages())
// => {"Elm", "Clojure", "C#"}
```

## 7. Comprueba si la lista es emocionante

Aunque te gustan todos los lenguajes, C# ocupa un lugar especial para ti. Por eso, una lista de lenguajes te emociona mucho si se cumple una de estas condiciones:

- El primer elemento de la lista es C#.
- El segundo elemento de la lista es C# y la lista contiene dos o tres lenguajes.

Implementa el método estático `Languages.IsExciting()` para comprobar si una lista de lenguajes es emocionante:

```csharp
Languages.IsExciting(Languages.GetExistingLanguages())
// => true
```

## 8. Elimina un lenguaje

Implementa el método estático `Languages.RemoveLanguage()` para eliminar un lenguaje específico de la lista.

```csharp
Languages.RemoveLanguage(Languages.GetExistingLanguages(), "Clojure")
// => { "C#", "Elm" }
```

## 9. Comprueba si todos los lenguajes de la lista son únicos

Implementa el método estático `Languages.IsUnique()` para comprobar si alguno de los lenguajes está repetido en la lista.

Se garantiza que la lista de lenguajes, es decir, el parámetro, no estará vacía cuando se llame a este método, y no importa si la lista se modifica.

```csharp
Languages.IsUnique(Languages.GetExistingLanguages())
// => true
```
