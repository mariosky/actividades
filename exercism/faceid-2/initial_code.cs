public class FacialFeatures
{
    public string EyeColor { get; }
    public decimal PhiltrumWidth { get; }

    public FacialFeatures(string eyeColor, decimal philtrumWidth)
    {
        EyeColor = eyeColor;
        PhiltrumWidth = philtrumWidth;
    }
    // TODO: implementa los métodos de igualdad y GetHashCode()
}

public class Identity
{
    public string Email { get; }
    public FacialFeatures FacialFeatures { get; }

    public Identity(string email, FacialFeatures facialFeatures)
    {
        Email = email;
        FacialFeatures = facialFeatures;
    }
    // TODO: implementa los métodos de igualdad y GetHashCode()
}

public class Authenticator
{
    public static bool AreSameFace(FacialFeatures faceA, FacialFeatures faceB)
    {
        throw new NotImplementedException("Implementa el método (static) Authenticator.AreSameFace().");
    }

    public bool IsAdmin(Identity identity)
    {
        throw new NotImplementedException("Implementa el método Authenticator.IsAdmin().");
    }

    public bool Register(Identity identity)
    {
        throw new NotImplementedException("Implementa el método Authenticator.Register().");
    }

    public bool IsRegistered(Identity identity)
    {
        throw new NotImplementedException("Implementa el método Authenticator.IsRegistered().");
    }

    public static bool AreSameObject(Identity identityA, Identity identityB)
    {
        throw new NotImplementedException("Implementa el método Authenticator.AreSameObject().");
    }
}
