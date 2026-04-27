# Instrucciones

En este ejercicio vas a verificar los permisos de cuentas de usuario en un foro de internet. El foro maneja tres permisos distintos:

- Read
- Write
- Delete

Hay tres tipos de cuentas, cada una con permisos predeterminados distintos:

- Guests: pueden leer publicaciones.
- Users: pueden leer y escribir publicaciones.
- Moderators: pueden leer, escribir y borrar publicaciones; tienen todos los permisos.

A veces los permisos individuales pueden modificarse. Por ejemplo, es posible darle a una cuenta `Guest` permiso para escribir también, o revocar todos sus permisos para dejarla sin ninguno.

## 1. Obtén los permisos predeterminados de un tipo de cuenta

Primero, define un enum `AccountType` para representar los tres tipos de cuenta: `Guest`, `User` y `Moderator`.

Después, define un enum `Permission` para representar los tres tipos de permiso: `Read`, `Write`, `Delete`, y dos adicionales: `All` para tener todos los permisos y `None` para no tener ninguno.

Luego implementa el método (_static_) `Permissions.Default()` para regresar los permisos predeterminados de un tipo de cuenta específico:

```csharp
Permissions.Default(AccountType.Guest)
// => Permission.Read
```

## 2. Otorga un permiso

Implementa el método (_static_) `Permissions.Grant()` que otorga, es decir, agrega, un permiso:

```csharp
Permissions.Grant(current: Permission.None, grant: Permission.Read)
// => Permission.Read
```

## 3. Revoca un permiso

Implementa el método (_static_) `Permissions.Revoke()` que revoca, es decir, elimina, un permiso:

```csharp
Permissions.Revoke(current: Permission.Read, revoke: Permission.Read)
// => Permission.None
```

## 4. Verifica un permiso

Implementa el método (_static_) `Permissions.Check()` que recibe los permisos actuales de la cuenta y verifica si está autorizada para un permiso dado:

```csharp
Permissions.Check(current: Permission.Write, check: Permission.Read)
// => false
```
