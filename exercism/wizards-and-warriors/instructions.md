# Instrucciones

En este ejercicio estás jugando un juego de rol llamado "Wizard and Warriors", que te permite jugar como `Wizard` o `Warrior`.

Hay reglas distintas para `Warrior` y `Wizard` que determinan cuántos puntos de daño causan.

Para `Warrior`, las reglas son:

- Causa 6 puntos de daño si el personaje al que ataca no es vulnerable.
- Causa 10 puntos de daño si el personaje al que ataca sí es vulnerable.

Para `Wizard`, las reglas son:

- Causa 12 puntos de daño si preparó un hechizo con anticipación.
- Causa 3 puntos de daño si no preparó un hechizo con anticipación.

En general, los personajes nunca son vulnerables. Sin embargo, los `Wizard` sí lo son si no prepararon un hechizo.

Tienes seis tareas que trabajan con personajes `Warrior` y `Wizard`.

## 1. Describe un personaje

Sobrescribe el método `ToString()` en la clase `Character` para devolver una descripción del personaje con el formato `"Character is a <CHARACTER_TYPE>"`.

```csharp
var warrior = new Warrior();
warrior.ToString();
// => "Character is a Warrior"
```

## 2. Haz que los personajes no sean vulnerables por defecto

Asegúrate de que el método `Character.Vulnerable()` siempre devuelva `false`.

```csharp
var warrior = new Warrior();
warrior.Vulnerable();
// => false
```

## 3. Permite que `Wizard` prepare un hechizo

Implementa el método `Wizard.PrepareSpell()` para permitir que un `Wizard` prepare un hechizo con anticipación.

```csharp
var wizard = new Wizard();
wizard.PrepareSpell();
```

## 4. Haz que `Wizard` sea vulnerable cuando no haya preparado un hechizo

Asegúrate de que el método `Vulnerable()` devuelva `true` si el `Wizard` no preparó un hechizo y `false` en caso contrario.

```csharp
var wizard = new Wizard();
wizard.Vulnerable();
// => true
```

## 5. Calcula los puntos de daño de `Wizard`

Implementa el método `Wizard.DamagePoints()` para devolver los puntos de daño causados: 12 cuando se preparó un hechizo y 3 cuando no.

```csharp
var wizard = new Wizard();
var warrior = new Warrior();

wizard.PrepareSpell();
wizard.DamagePoints(warrior);
// => 12
```

## 6. Calcula los puntos de daño de `Warrior`

Implementa el método `Warrior.DamagePoints()` para devolver los puntos de daño causados: 10 cuando el objetivo es vulnerable y 6 cuando no lo es.

```csharp
var warrior = new Warrior();
var wizard = new Wizard();

warrior.DamagePoints(wizard);
// => 10
```
