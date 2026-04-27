abstract class Character
{
    protected Character(string characterType)
    {
        throw new NotImplementedException("Por favor implementa el constructor Character()");
    }

    public abstract int DamagePoints(Character target);

    public virtual bool Vulnerable()
    {
        throw new NotImplementedException("Por favor implementa el método Character.Vulnerable()");
    }

    public override string ToString()
    {
        throw new NotImplementedException("Por favor implementa el método Character.ToString()");
    }
}

class Warrior : Character
{
    public Warrior() : base("TODO")
    {
    }

    public override int DamagePoints(Character target)
    {
        throw new NotImplementedException("Por favor implementa el método Warrior.DamagePoints()");
    }
}

class Wizard : Character
{
    public Wizard() : base("TODO")
    {
    }

    public override int DamagePoints(Character target)
    {
        throw new NotImplementedException("Por favor implementa el método Wizard.DamagePoints()");
    }

    public void PrepareSpell()
    {
        throw new NotImplementedException("Por favor implementa el método Wizard.PrepareSpell()");
    }
}
