public class CalculationException : Exception
{
    public CalculationException(int operand1, int operand2, string message, Exception inner)
    // TODO: completa la definición del constructor
    {
    }

    public int Operand1 { get; }
    public int Operand2 { get; }
}

public class CalculatorTestHarness
{
    private Calculator calculator;

    public CalculatorTestHarness(Calculator calculator)
    {
        this.calculator = calculator;
    }

    public string TestMultiplication(int x, int y)
    {
        throw new NotImplementedException("Implementa el método CalculatorTestHarness.TestMultiplication().");
    }

    public void Multiply(int x, int y)
    {
        throw new NotImplementedException("Implementa el método CalculatorTestHarness.Multiply().");
    }
}


// Por favor no modifiques el código de abajo.
// Si ocurre overflow en la operación de multiplicación,
// entonces se lanza una System.OverflowException.
public class Calculator
{
    public int Multiply(int x, int y)
    {
        checked
        {
            return x * y;
        }
    }
}
