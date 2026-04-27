# Instrucciones

En este ejercicio vas a ayudar a una pareja de preparatoria a expresar su amor en redes sociales.

## 1. Muestra los nombres de la pareja separados por un corazón

Implementa el método estático `HighSchoolSweethearts.DisplaySingleLine()` para recibir dos nombres y mostrarlos separados por un corazón.
El texto formateado debe tener 61 caracteres de ancho, con el corazón en el centro de la cadena.

Se garantiza que todos los nombres caben bien dentro del ancho de la línea.

```csharp
HighSchoolSweethearts.DisplaySingleLine("Lance Green", "Pat Riley");
// => "                  Lance Green ♡ Pat Riley                    "
```

## 2. Muestra las iniciales de la pareja dentro de un corazón en ASCII art

Implementa el método estático `HighSchoolSweethearts.DisplayBanner()` que muestra los dos conjuntos de iniciales separados con un signo `+`.

```csharp
HighSchoolSweethearts.DisplayBanner("L. G.", "P. R.");
// see the ascii art below
```

```
     ******       ******
   **      **   **      **
 **         ** **         **
**            *            **
**                         **
**     L. G.  +  P. R.     **
 **                       **
   **                   **
     **               **
       **           **
         **       **
           **   **
             ***
              *
```

## 3. Muestra formatos sensibles a la configuración regional para estudiantes de intercambio alemanes

Implementa el método estático `HighSchoolSweethearts.DisplayGermanExchangeStudents()` para mostrar la fecha de inicio de la relación y su duración para estudiantes de intercambio alemanes.

```csharp
HighSchoolSweethearts.DisplayGermanExchangeStudents("Norbert", "Heidi", new DateTime(2019, 1, 22), 1535.22f);
// => "Norbert and Heidi have been dating since 22.01.2019 - that's 1.535,22 hours"
```
