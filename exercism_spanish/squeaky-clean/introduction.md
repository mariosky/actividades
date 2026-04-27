# Introducción

## Caracteres

El tipo `char` de C# es una cantidad de 16 bits que representa las unidades mínimas direccionables de texto.
Varios `char` pueden formar una cadena como `"word"`, o bien pueden procesarse de manera independiente. Sus literales se escriben entre comillas simples, por ejemplo `'A'`.

Los `char` de C# usan codificación Unicode UTF-16, por lo que además del alfabeto latino pueden representar prácticamente todos los sistemas de escritura usados en el mundo, por ejemplo la letra griega `'β'`.

Hay muchos métodos integrados para inspeccionar y manipular `char`. Puedes encontrarlos como métodos estáticos de la clase `System.Char`.

## StringBuilder

Los `char` a veces se usan junto con un objeto `StringBuilder`.
Este objeto tiene métodos que permiten construir y manipular una cadena carácter por carácter. Al final del proceso, se puede llamar a `ToString` para obtener la cadena completa.
