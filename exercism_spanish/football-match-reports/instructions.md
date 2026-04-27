# Instrucciones

Estás desarrollando un sistema para ayudar al personal del sitio web de un club de futbol a reportar partidos.
Este sistema puede analizar distintos aspectos del encuentro, tanto dentro como fuera de la cancha, y convertirlos en un flujo de eventos.

## 1. Genera descripciones de jugadores a partir de su número de camiseta

El equipo siempre juega con una formación 4-3-3 y nunca aceptó del todo el cambio de reglas de 1965 que permite sustituciones, mucho menos planteles ampliados.

Las descripciones de los jugadores son las siguientes:

```text
1 -> "goalie"
2 -> "left back"
3 & 4 -> "center back"
5 -> "right back"
6, 7 & 8 -> "midfielder"
9 -> "left wing"
10 -> "striker"
11 -> "right wing"
```

Implementa el método estático `PlayAnalyzer.AnalyzeOnField()` para regresar una descripción del jugador según su número de camiseta.

```csharp
PlayAnalyzer.AnalyzeOnField(10);
// => "striker"
```

## 2. Maneja números de camiseta desconocidos

Modifica el método `PlayAnalyzer.AnalyzeOnField()` para que regrese `UNKNOWN` cuando reciba un número fuera del rango 1-11.

## 3. Extiende la cobertura para incluir actividad fuera de la cancha

Implementa el método `PlayAnalyzer.AnalyzeOffField()` para regresar descripciones de actividades y personajes alrededor del campo de juego.
Este método recibe diferentes tipos de datos que deben analizarse y convertirse en texto apropiado para ayudar al equipo periodístico.

Para comenzar, cubrirás datos relacionados con el estadio:

- The current number of supporters in the stadium (any `int`)
- Announcements made over the stadium's PA system (any `string`)

Los tipos de datos desconocidos no deben procesarse, así que si el método recibe un tipo diferente, debe regresar una cadena vacía.

```csharp
PlayAnalyzer.AnalyzeOffField(5000);
// => "There are 5000 supporters at the match."

PlayAnalyzer.AnalyzeOffField("5 minutes to go!");
// => "5 minutes to go!"

PlayAnalyzer.AnalyzeOffField(0.5);
// => ""
```

## 4. Reporta incidentes durante el partido

Modifica el método `PlayAnalyzer.AnalyzeOffField()` para regresar descripciones de incidentes que ocurren durante el partido.

Los incidentes pueden ser cualquier subclase del tipo `Incident` y contendrán una descripción del incidente.
Las lesiones son un tipo especial de incidente porque provocan que el partido se detenga, así que deben tratarse de forma distinta.

```csharp
PlayAnalyzer.AnalyzeOffField(new Foul());
// => "The referee deemed a foul."

PlayAnalyzer.AnalyzeOffField(new Injury(8));
// => "Oh no! Player 8 is injured. Medics are on the field."
```

## 5. Reporta información sobre entrenadores del club

Modifica el método `PlayAnalyzer.AnalyzeOffField()` para mencionar a los entrenadores presentes durante el partido.

Las personas entrenadoras son instancias del tipo `Manager` y tienen un nombre y el nombre del club que dirigen.
El club de una persona entrenadora puede ser desconocido; en ese caso estará en `null`.
Si no se conoce el club, no debe incluirse en la descripción.

```csharp
PlayAnalyzer.AnalyzeOffField(new Manager("José Mário dos Santos Mourinho Félix", null));
// => "José Mário dos Santos Mourinho Félix"

PlayAnalyzer.AnalyzeOffField(new Manager("Jürgen Klopp", "Liverpool"));
// => "Jürgen Klopp (Liverpool)"
```
