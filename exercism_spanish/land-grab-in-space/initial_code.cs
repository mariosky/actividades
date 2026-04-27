public struct Coord
{
    public Coord(ushort x, ushort y)
    {
        X = x;
        Y = y;
    }

    public ushort X { get; }
    public ushort Y { get; }
}

public struct Plot
{
    // TODO: completa la implementación del struct Plot
}


public class ClaimsHandler
{
    public void StakeClaim(Plot plot)
    {
        throw new NotImplementedException("Implementa el método ClaimsHandler.StakeClaim().");
    }

    public bool IsClaimStaked(Plot plot)
    {
        throw new NotImplementedException("Implementa el método ClaimsHandler.IsClaimStaked().");
    }

    public bool IsLastClaim(Plot plot)
    {
        throw new NotImplementedException("Implementa el método ClaimsHandler.IsLastClaim().");
    }

    public Plot GetClaimWithLongestSide()
    {
        throw new NotImplementedException("Implementa el método ClaimsHandler.GetClaimWithLongestSide().");
    }
}
