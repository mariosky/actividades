# Instrucciones

Estás implementando un sistema ORM, es decir, Object Relational Mapping, sobre una base de datos proporcionada por otro equipo.

La base de datos solo puede manejar una transacción a la vez.

En esta etapa no se requiere logging ni otro tipo de manejo adicional de errores.

Nota que, internamente, la base de datos transita por varios estados: `Closed`, `TransactionStarted`, `DataWritten`, `Invalid` y nuevamente `Closed`. Puedes asumir que al inicio de cada ejercicio la base de datos está en estado `Closed`.

La base de datos tiene los siguientes métodos de instancia:

- `Database.BeginTransaction()` inicia una transacción en la base de datos. Si se llama cuando la base no está en estado `Closed`, entonces se lanza una excepción. Si tiene éxito, el estado interno cambia a `TransactionStarted`.
- `Database.Write(string data)` escribe datos dentro de la transacción. Si recibe datos inválidos, se lanza una excepción. Si intentas llamarlo sin haber llamado antes a `BeginTransaction()`, también se lanzará una excepción. Si tiene éxito, el estado interno cambia a `DataWritten`.
- `Database.EndTransaction()` confirma la transacción en la base de datos. Puede lanzar una excepción si no logra cerrarla o si `Database.BeginTransaction()` no había sido llamado.
- Una llamada a `Database.Dispose()` limpia la base de datos si se lanza una excepción durante una transacción. Esto cambia el estado interno de la base a `Closed`.

El estado de la base de datos puede consultarse mediante `database.DbState`.

El estado de la base puede tomar uno de los siguientes valores:

- TransactionStarted
- DataWritten
- Invalid
- Closed

## 1. Inicia una transacción

Implementa `Orm.Begin()` para iniciar una transacción en la base de datos. Si la base no inicia en estado `State.Closed`, entonces debe lanzar `InvalidOperationException`.

```csharp
var orm = new Orm(new Database());
orm.Begin();
// => database has an internal state of State.TransactionStarted
```

## 2. Escribe datos en la base de datos

Implementa `Orm.Write()` para escribir datos en la base de datos. Si la base no comienza en estado `State.TransactionStarted`, o si se intenta escribir información inválida, entonces debe lanzarse `InvalidOperationException`. Si la escritura falla, el `Orm` debe limpiar la base de datos.

```csharp
var orm = new Orm(new Database());
orm.Begin();
orm.Write("some data");
// => database has an internal state of State.DataWritten
orm.Write("bad write");
// => database has an internal state of State.Closed
```

## 3. Confirma datos previamente escritos en la base

Implementa `Orm.Commit()` para confirmar los datos. Si el commit falla, entonces debes limpiar la base de datos. Si la base no comienza en estado `State.DataWritten`, debe lanzarse `InvalidOperationException`.

```csharp
var orm = new Orm(new Database());
orm.Begin();
orm.Write("some data");
orm.Commit();
// => database has an internal state of State.Closed
orm.Begin();
orm.Write("bad commit");
orm.Commit();
// => database has an internal state of State.Closed
```

## 4. Asegura que la base se limpie correctamente si el ORM se cierra a media transacción

Implementa la interfaz `IDisposable` en la clase `Orm`. Se garantiza que la llamada tendrá éxito.

```csharp
var db = new Database();
var orm = new Orm(db);
orm.Begin();
orm.Write("some data");
orm.Dispose();
// => database has an internal state of State.Closed
```
