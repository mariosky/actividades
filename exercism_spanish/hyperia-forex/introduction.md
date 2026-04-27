# Introducción

## Sobrecarga de operadores

Los principales operadores aritméticos y de comparación pueden adaptarse para usarse con tus propias clases y structs. A esto se le conoce como _operator overloading_.

La mayoría de los operadores tienen la forma:

```csharp
static <return type> operator <operator symbols>(<parameters>);
```

Los operadores de conversión tienen la forma:

```csharp
static (explicit|implicit) operator <cast-to-type>(<cast-from-type> <parameter name>);
```

Los operadores se comportan de forma muy similar a los métodos estáticos. El símbolo del operador toma el lugar del identificador del método, y aun así tienen parámetros y tipo de retorno. Las reglas de tipos para parámetros y retorno suelen seguir la intuición, y puedes apoyarte en el compilador para recibir guía detallada.
