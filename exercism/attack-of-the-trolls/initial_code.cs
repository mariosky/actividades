// TODO: define el enum 'AccountType'

// TODO: define el enum 'Permission'

static class Permissions
{
    public static Permission Default(AccountType accountType)
    {
        throw new NotImplementedException("Implementa el método (static) Permissions.Default().");
    }

    public static Permission Grant(Permission current, Permission grant)
    {
        throw new NotImplementedException("Implementa el método (static) Permissions.Grant().");
    }

    public static Permission Revoke(Permission current, Permission revoke)
    {
        throw new NotImplementedException("Implementa el método (static) Permissions.Revoke().");
    }

    public static bool Check(Permission current, Permission check)
    {
        throw new NotImplementedException("Implementa el método (static) Permissions.Check().");
    }
}
