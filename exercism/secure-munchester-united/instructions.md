# Instrucciones

Nuestro club de futbol [exercise:csharp/football-match-reports]() está subiendo en las ligas, y te invitaron a hacer más trabajo, esta vez en el sistema de impresión de pases de seguridad.

La jerarquía de clases del personal de apoyo es la siguiente:

```
TeamSupport (interface)
├ Chairman
├ Manager
└ Staff (abstract)
    ├ Physio
    ├ OffensiveCoach
    ├ GoalKeepingCoach
    └ Security
        ├ SecurityJunior
        ├ SecurityIntern
        └ PoliceLiaison
```

Como parte del código fuente del ejercicio se proporciona una implementación completa de la jerarquía.

Todos los datos que recibe el generador de pases de seguridad ya fueron validados y se garantiza que no son nulos.

## 1. Obtén el nombre visible de una persona del equipo de apoyo siempre que sea parte del personal

Implementa el método `SecurityPassMaker.GetDisplayName()`. Debe devolver el valor del campo `Title` para instancias de todas las clases derivadas de `Staff` y, en cualquier otro caso, `"Too Important for a Security Pass"`.

```csharp
var spm = new SecurityPassMaker();
spm.GetDisplayName(new Manager());
// => "Too Important for a Security Pass"
spm.GetDisplayName(new Physio());
// => "The Physio"
```

## 2. Personaliza el nombre visible del equipo de seguridad

Modifica el método `SecurityPassMaker.GetDisplayName()`. Debe comportarse como en la tarea 1, excepto que si la persona del personal pertenece al equipo de seguridad, ya sea de tipo `Security` o una clase derivada, entonces debe mostrarse el texto `" Priority Personnel"` después del título.

```csharp
var spm = new SecurityPassMaker();
spm.GetDisplayName(new Physio());
// => "The Physio"
var spm2 = new SecurityPassMaker();
spm2.GetDisplayName(new Security());
// => "Security Team Member Priority Personnel"
spm2.GetDisplayName(new SecurityJunior());
// => "Security Junior Priority Personnel"
```

## 3. Marca como personal prioritario solo a los miembros principales del equipo de seguridad

Modifica el método `SecurityPassMaker.GetDisplayName()`. Debe comportarse como en la tarea 2, excepto que el texto `" Priority Personnel"` no debe mostrarse para instancias de tipo `SecurityJunior`, `SecurityIntern` y `PoliceLiaison`.

```csharp
var spm2 = new SecurityPassMaker();
spm2.GetDisplayName(new Security());
// => "Security Team Member Priority Personnel"
spm2.GetDisplayName(new SecurityJunior());
// => "Security Junior"
```
