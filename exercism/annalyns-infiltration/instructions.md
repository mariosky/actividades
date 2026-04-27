# Instrucciones

En este ejercicio vas a implementar la lógica de una misión para un nuevo juego RPG que está desarrollando una persona amiga tuya.

La protagonista del juego es Annalyn, una chica valiente que tiene un perro feroz y muy leal. Por desgracia, ocurre un desastre: su mejor amiga fue secuestrada mientras buscaba bayas en el bosque.

Annalyn intentará encontrar y liberar a su mejor amiga. Para esta misión, puede decidir llevar o no a su perro.

Después de seguir el rastro durante un tiempo, encuentra el campamento donde tienen prisionera a su amiga. Resulta que hay dos secuestradores: un caballero poderoso y una arquera astuta.

Ahora Annalyn debe decidir cuáles de las siguientes acciones puede realizar:

- _Ataque rápido_: puede hacerlo si el caballero está dormido, porque le toma tiempo ponerse la armadura y queda vulnerable.
- _Espiar_: puede espiar al grupo si al menos una de las tres personas está despierta. Si todas duermen, espiar sería perder el tiempo.
- _Señalizar a la prisionera_: puede comunicarse con sonidos de aves si la prisionera está despierta y la arquera está dormida. Las arqueras conocen esas señales y podrían interceptar el mensaje.
- _Liberar a la prisionera_: Annalyn puede intentar entrar al campamento a escondidas para rescatarla.
  Es una acción riesgosa y solo puede funcionar de una de estas dos maneras:
  - Si Annalyn lleva a su perro, puede rescatar a la prisionera siempre que la arquera esté dormida.
    El caballero le tiene miedo al perro y la arquera no tendrá tiempo de reaccionar antes de que escapen.
  - Si Annalyn no lleva a su perro, entonces ella y la prisionera deben actuar con mucho sigilo.
    Annalyn puede liberarla si la prisionera está despierta y tanto el caballero como la arquera están dormidos. Si la prisionera está dormida, no podrá rescatarla, porque se asustaría con la aparición repentina de Annalyn y despertaría a sus captores.

Tu tarea es implementar la lógica para determinar si cada una de esas acciones está disponible, según el estado de los tres personajes y si el perro de Annalyn está presente o no.

## 1. Verifica si puede hacer un ataque rápido

Implementa el método (_static_) `QuestLogic.CanFastAttack()` que recibe un valor booleano para indicar si el caballero está despierto. El método debe regresar `true` si se puede hacer un ataque rápido. En cualquier otro caso, debe regresar `false`:

```csharp
var knightIsAwake = true;
QuestLogic.CanFastAttack(knightIsAwake);
// => false
```

## 2. Verifica si se puede espiar al grupo

Implementa el método (_static_) `QuestLogic.CanSpy()` que recibe tres valores booleanos para indicar si el caballero, la arquera y la prisionera están despiertos. El método debe regresar `true` si se puede espiar al grupo. En cualquier otro caso, debe regresar `false`:

```csharp
var knightIsAwake = false;
var archerIsAwake = true;
var prisonerIsAwake = false;
QuestLogic.CanSpy(knightIsAwake, archerIsAwake, prisonerIsAwake);
// => true
```

## 3. Verifica si se puede señalizar a la prisionera

Implementa el método (_static_) `QuestLogic.CanSignalPrisoner()` que recibe dos valores booleanos para indicar si la arquera y la prisionera están despiertas. El método debe regresar `true` si se puede enviar la señal. En cualquier otro caso, debe regresar `false`:

```csharp
var archerIsAwake = false;
var prisonerIsAwake = true;
QuestLogic.CanSignalPrisoner(archerIsAwake, prisonerIsAwake);
// => true
```

## 4. Verifica si se puede liberar a la prisionera

Implementa el método (_static_) `QuestLogic.CanFreePrisoner()` que recibe cuatro valores booleanos. Los primeros tres parámetros indican si el caballero, la arquera y la prisionera están despiertos. El último parámetro indica si el perro de Annalyn está presente. El método debe regresar `true` si la prisionera puede ser liberada con base en ese estado. En cualquier otro caso, debe regresar `false`:

```csharp
var knightIsAwake = false;
var archerIsAwake = true;
var prisonerIsAwake = false;
var petDogIsPresent = false;
QuestLogic.CanFreePrisoner(knightIsAwake, archerIsAwake, prisonerIsAwake, petDogIsPresent);
// => false
```
