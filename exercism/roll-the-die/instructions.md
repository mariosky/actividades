# Instrucciones

Siguiendo con el tema del juego de magos y guerreros, es momento de agregar un método general para lanzar un dado. Será el clásico dado de 18 caras con valores del 1 al 18. Las y los jugadores también generan la fuerza de un hechizo.

## 1. Permite que una persona jugadora de _wizards and warriors_ lance un dado

Implementa un método `RollDie()` en la clase `Player`.

```csharp
var player = new Player();
player.RollDie();
// => >= 1 <= 18
```

## 2. Las y los jugadores necesitan su fuerza. Proporciona una forma de generar la fuerza del hechizo

Implementa un método `GenerateSpellStrength()` en la clase `Player`. La fuerza del hechizo debe estar entre `0.0` y `100.0`, sin incluir `100.0`.

Ten en cuenta que la fuerza del hechizo debe ser un número real, no un entero, para reducir la posibilidad de un empate al comparar la fuerza de dos adversarios.

```csharp
var player = new Player();
player.GenerateSpellStrength();
// => >= 0.0 < 100.0
```
