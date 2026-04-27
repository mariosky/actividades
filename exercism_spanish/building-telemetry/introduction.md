# Introducción

## Parámetros

Este ejercicio aborda algunos detalles sobre los parámetros de métodos y su uso en C#.

Los parámetros transmiten información desde el método que llama hacia el método llamado.

- El comportamiento de los parámetros puede modificarse con modificadores como `ref` y `out`.

- Un parámetro con el modificador `out` devuelve un valor desde el método llamado hacia quien lo invoca. Ese parámetro puede pasarse sin estar inicializado y, dentro del método llamado, se trata como si al entrar no tuviera valor asignado. La mejor manera de entender el comportamiento y las reglas de estos modificadores es por medio de ejemplos y mensajes del compilador.

```csharp
void Foo(out int val)
{
    val = 42;
}
void Bar(int val)
{
    val = 42;
}

int importantValue = 1729;
Foo(out importantValue);
var result = importantValue == 42;
// => true

importantValue = 1729;
Bar(importantValue);
result = importantValue == 1729;
// => true
```

- Los parámetros `out` deben recibir un valor dentro del método llamado.

- Un parámetro con el modificador `ref` pasa un valor al método llamado. Cuando el método termina, quien llamó verá reflejados en ese mismo parámetro los cambios que se hayan hecho.

```csharp
void Foo(ref int val)
{
    val *= 7;
}

int importantValue = 6;
Foo(ref importantValue);
return importantValue;
// => 42
```

- Los parámetros `ref` deben ser variables, porque el método llamado opera directamente sobre el parámetro tal como lo ve quien llama.
- Los modificadores `out` y `ref` son obligatorios tanto en la firma del método llamado como en el sitio donde se hace la llamada.
