# Instrucciones

Te pidieron hacer más trabajo sobre el sistema de autenticación de la red.

Además de que la identidad del administrador esté codificada directamente en el sistema durante el desarrollo, ahora también quieren que las personas desarrolladoras senior reciban el mismo trato.

## 1. Guarda los datos del administrador del sistema y hazlos disponibles

Los datos del administrador son los siguientes:

| Email        | Eye Color | Philtrum Width | Name     | Address 1 | Address 2 |
| ------------ | --------- | -------------- | -------- | --------- | --------- |
| admin@ex.ism | green     | 0.9            | Chanakya | Mumbai    | India     |

Implementa la propiedad `Authenticator.Admin` para regresar los datos de identidad del administrador del sistema. El nombre y cada parte de la dirección deben aparecer en elementos separados de la lista `NameAndAddress`.

```csharp
var authenticator = new Authenticator();
authenticator.Admin;
// => {"admin@ex.ism", {"green", 0.9m}, ["Chanakya", "Mumbai", "India"]}
```

## 2. Guarda los datos de las personas desarrolladoras y hazlos disponibles como diccionario

Los datos de las personas desarrolladoras son los siguientes:

| Email         | Eye Color | Philtrum Width | Name     | Address 1 | Address 2 |
| ------------- | --------- | -------------- | -------- | --------- | --------- |
| bert@ex.ism   | blue      | 0.8            | Bertrand | Paris     | France    |
| anders@ex.ism | brown     | 0.85           | Anders   | Redmond   | USA       |

Implementa la propiedad `Authenticator.Developers` para regresar los datos de identidad de las personas desarrolladoras. La llave del diccionario es el nombre de la persona desarrolladora.

```csharp
var authenticator = new Authenticator();
authenticator.Developers;
// => ["Bertrand"] = {"bert@ex.ism", {"blue", 0.8m}, ["Bertrand", "Paris", "France"]},
// ["Anders"] = {"anders@ex.ism", {"brown", 0.85m}, ["Anders", "Redmond", "USA"]},

```
