# Introducción

## Filtrado de excepciones

`when` es la palabra clave usada para filtrar excepciones. Se coloca después de la instrucción `catch` y puede recibir una expresión booleana que use cualquier valor disponible en ese ámbito. Si la expresión se evalúa como verdadera, entonces se ejecuta el bloque asociado con ese `catch`; de lo contrario, se evalúa el siguiente `catch`, si existe.

```csharp
try
{
    // do stuff
}
catch (Exception ex) when (ex.Message != "")
{
    // output the message when it is not empty
}
catch (Exception ex)
{
    // show stack trace or something.
}
```

## Excepciones definidas por el usuario

Una excepción definida por el usuario es cualquier clase en tu código que derive de `System.Exception`. Está sujeta a todas las reglas de herencia de clases, pero además el compilador y el runtime tratan estas clases de manera especial, permitiendo que sus instancias se lancen y capturen fuera del flujo normal de control, como se vio en el ejercicio `exceptions`.

Las excepciones definidas por el usuario suelen utilizarse para transportar información adicional, como un mensaje y otros datos relevantes que deban estar disponibles para quien las capture.
