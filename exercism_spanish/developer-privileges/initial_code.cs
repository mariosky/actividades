public class Authenticator
{
    // TODO: implementa la propiedad Authenticator.Admin
    public Identity Admin { get; }

    // TODO: implementa la propiedad Authenticator.Developers
    public IDictionary<string, Identity> Developers { get; }
}

//**** por favor no modifiques la clase FacialFeatures ****
public class FacialFeatures
{
    public required string EyeColor { get; set; }
    public required decimal PhiltrumWidth { get; set; }
}

//**** por favor no modifiques la clase Identity ****
public class Identity
{
    public required string Email { get; set; }
    public required FacialFeatures FacialFeatures { get; set; }
    public required IList<string> NameAndAddress { get; set; }
}
