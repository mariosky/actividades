# Instrucciones

En este ejercicio estás jugando un juego de rol llamado "Wizard and Warriors" con tus mejores amistades. Tú eres la persona que dirige el juego y tienes la tarea de hacer que el mundo cobre vida para quienes juegan. Una parte clave de eso es describir el juego: el estado de un personaje, el aspecto del pueblo que visitan, etcétera.

Tienes cinco tareas en las que describirás distintas partes del juego.

## 1. Describe un personaje

Cada personaje tiene una clase, un nivel y una cantidad de puntos de vida, y se describe así: `"You're a level <LEVEL> <CLASS> with <HIT_POINTS> hit points."`. Implementa el método (estático) `GameMaster.Describe` que recibe un `Character` como único parámetro y devuelve su descripción.

```csharp
var character = new Character();
character.Class = "Wizard";
character.Level = 4;
character.HitPoints = 28;

GameMaster.Describe(character);
// => "You're a level 4 Wizard with 28 hit points."
```

## 2. Describe un destino

Cada destino tiene un nombre y una cantidad de habitantes, y se describe así: `"You've arrived at <NAME>, which has <INHABITANTS> inhabitants."`. Implementa el método (estático) `GameMaster.Describe` que recibe un `Destination` como único parámetro y devuelve su descripción.

```csharp
var destination = new Destination();
destination.Name = "Muros";
destination.Inhabitants = 732;

GameMaster.Describe(destination);
// => "You've arrived at Muros, which has 732 inhabitants."
```

## 3. Describe el método de viaje

Los personajes pueden viajar a un destino de una de estas dos maneras:

- Caminando, descrito como: `"You're traveling to your destination by walking."`
- A caballo, descrito como: `"You're traveling to your destination on horseback."`

Implementa el método (estático) `GameMaster.Describe` que recibe un `TravelMethod` como único parámetro y devuelve su descripción.

```csharp
GameMaster.Describe(TravelMethod.Horseback);
// => "You're traveling to your destination on horseback."
```

## 4. Describe a un personaje viajando a un destino

Cuando un personaje viaja a un destino, se describe como una combinación de las descripciones individuales: `"<CHARACTER> <TRAVEL_METHOD> <DESTINATION>"`. Implementa el método (estático) `GameMaster.Describe` que recibe un `Character`, un `Destination` y un `TravelMethod` como parámetros y devuelve su descripción.

```csharp
var character = new Character();
character.Class = "Wizard";
character.Level = 4;
character.HitPoints = 28;

var destination = new Destination();
destination.Name = "Muros";
destination.Inhabitants = 732;

GameMaster.Describe(character, destination, TravelMethod.Horseback);
// => "You're a level 4 Wizard with 28 hit points. You're traveling to your destination on horseback. You've arrived at Muros, which has 732 inhabitants."
```

## 5. Describe a un personaje viajando a un destino sin especificar el método de viaje

En la mayoría de los casos, los personajes viajan a un destino caminando. Para mayor comodidad, quienes juegan pueden omitir el método de viaje; en ese caso, se asumirá que van caminando. Implementa el método (estático) `GameMaster.Describe` que recibe un `Character` y un `Destination` como parámetros y devuelve su descripción.

```csharp
var character = new Character();
character.Class = "Wizard";
character.Level = 4;
character.HitPoints = 28;

var destination = new Destination();
destination.Name = "Muros";
destination.Inhabitants = 732;

GameMaster.Describe(character, destination);
// => "You're a level 4 Wizard with 28 hit points. You're traveling to your destination by walking. You've arrived at Muros, which has 732 inhabitants."
```
