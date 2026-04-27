# Instrucciones

Estás trabajando en un sistema para simplificar el proceso de inicio de sesión en la red de tu organización. Las tareas se enfocan en la parte de autenticación. El sistema usa reconocimiento facial para comprobar la identidad.

En todos los casos, el parámetro de color de ojos está garantizado como distinto de `null`.

## 1. Asegura que los rasgos faciales coincidan

Implementa `Authenticator.AreSameFace()` para revisar que dos rostros coincidan.

Agrega rutinas de igualdad para la clase `FacialFeatures`.

```csharp
Authenticator.AreSameFace(new FacialFeatures("green", 0.9m), new FacialFeatures("green", 0.9m);
// => true
Authenticator.AreSameFace(new FacialFeatures("blue", 0.9m), new FacialFeatures("green", 0.9m);
// => false
```

## 2. Autentica al administrador del sistema

A pesar de tus objeciones, la persona administradora del sistema insiste en tener una identidad integrada durante las pruebas de aceptación, para que siempre pueda autenticarse.

The admin's email is admin@exerc.ism. They have green eyes and a philtrum with a width of 0.9.

Agrega rutinas de igualdad para la clase `Identity`.

Implementa el método `Authenticator.IsAdmin()` para revisar que la identidad recibida coincida con la del administrador.

```csharp
var authenticator = new Authenticator();
authenticator.IsAdmin(new Identity("admin@exerc.ism", new FacialFeatures("green", 0.9m)));
// => true
authenticator.IsAdmin(new Identity("admin@thecompetition.com", new FacialFeatures("green", 0.9m)));
// => false
```

## 3. Registra nuevas identidades

Implementa el método `Authenticator.Register()` para guardar una identidad dentro del autenticador, de manera que las llamadas a `IsRegistered()` regresen `true` para esa identidad; en cualquier otro caso, `IsRegistered()` debe regresar `false`.

Para detectar intentos duplicados de registro, si la identidad ya estaba registrada entonces `Authenticator.Register()` debe regresar `false`; en caso contrario, debe regresar `true`.

```csharp
var authenticator = new Authenticator();
authenticator.Register(new Identity("tunde@thecompetition.com", new FacialFeatures("blue", 0.9m)));
// => true
authenticator.IsRegistered(new Identity("tunde@thecompetition.com", new FacialFeatures("blue", 0.9m)));
// => true
authenticator.Register(new Identity("tunde@thecompetition.com", new FacialFeatures("blue", 0.9m)));
// => false
```

## 4. Evita autenticar identidades no válidas

Implementa el método `Authenticator.IsRegistered()` y asegúrate de que regrese `false` cuando todavía no se haya registrado ninguna identidad.

```csharp
var authenticator = new Authenticator();
authenticator.IsRegistered(new Identity("alice@thecompetition.com", new FacialFeatures("blue", 0.8m)));
// => false
```

## 5. Agrega diagnósticos para detectar múltiples intentos de autenticación

Se reportó un bug donde el método `Authenticator.IsRegistered()` se llama varias veces en rápida sucesión para la misma identidad. Sospechas que hay una especie de rebote donde exactamente el mismo registro se envía varias veces. Tu tarea es agregar una rutina de diagnóstico `Authenticator.AreSameObject()` para apoyar las pruebas que se hagan. La rutina compara dos objetos y regresa `true` si son exactamente la misma instancia; en caso contrario, regresa `false`.

```csharp
var identityA = new Identity("alice@thecompetition.com", new FacialFeatures("blue", 0.9m));
var identityB = identityA;
Authenticator.AreSameObject(identityA, identityB);
// => true

var identityC = new Identity("alice@thecompetition.com", new FacialFeatures("blue", 0.9m));
var identityD = new Identity("alice@thecompetition.com", new FacialFeatures("blue", 0.9m));
Authenticator.AreSameObject(identityC, identityD);
// => false
```
