# Instrucciones

Has vuelto a trabajar en el sistema ORM, es decir, Object Relational Mapping, del ejercicio anterior.

El análisis de uso del ORM muestra que el 95% de las transacciones se ejecutan desde un solo método llamador, así que se decidió que sería más apropiado tener un solo método del ORM que abra, escriba y confirme una transacción.

La base de datos tiene los siguientes métodos de instancia:

- `Database.BeginTransaction()` inicia una transacción en la base de datos.
- `Database.Write(string data)` escribe datos dentro de la transacción. Si recibe datos inválidos, se lanza una excepción. Si intentas llamarlo sin haber llamado antes a `BeginTransaction()`, también se lanzará una excepción. Si tiene éxito, el estado interno de la base cambiará a `DataWritten`.
- `Database.EndTransaction()` confirma la transacción en la base. Puede lanzar una excepción si no logra cerrarla o si `Database.BeginTransaction()` no había sido llamado.
- Una llamada a `Database.Dispose()` limpia la base de datos si se lanza una excepción durante una transacción. Esto cambiará el estado de la base a `Closed`.

## 1. Escribe en la base de datos

Implementa el método `Orm.Write()` para iniciar una transacción, escribir los datos recibidos y confirmar la transacción. Todas las excepciones, incluida `InvalidOperationException`, deben dejarse pasar hacia quien llama, sin logging ni ninguna otra intervención.

```csharp
Database db = new Database();
Orm orm = new Orm(db);
orm.Write("good write");
// => database has an internal state of State.Closed
orm.Write("bad write");
// => an exception is thrown but database is left with an internal state of State.Closed
orm.Write("bad commit");
// => an exception is thrown but database is left with an internal state of State.Closed
```

## 2. Escribe en la base y regresa una indicación de éxito

Han pasado algunos meses desde que se introdujo `Orm.Write()` y el equipo está dividido. Muchas personas desarrolladoras preferirían que el ORM manejara los errores cuando se lanzan excepciones y simplemente regresara una indicación de éxito a quien llama.

Implementa el método `Orm.WriteSafely()` para iniciar una transacción, escribir los datos recibidos y confirmar la transacción, tal como antes. Debe regresar `true` si la escritura fue exitosa, o `false` en caso contrario. No intentes registrar la excepción.

```csharp
Database db = new Database();
Orm orm = new Orm(db);
orm.WriteSafely("good write");
// => true
orm.WriteSafely("bad write");
// => false
orm.WriteSafely("bad commit");
// => false
```
