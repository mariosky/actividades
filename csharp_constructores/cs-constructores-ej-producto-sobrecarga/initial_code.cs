public class Producto
{
    public string Sku { get; }
    public string Nombre { get; }
    public decimal Precio { get; }
    public int Stock { get; }

    public Producto(string sku, string nombre, decimal precio, int stock)
    {
        throw new NotImplementedException("Por favor implementa el constructor principal de Producto");
    }

    public Producto(string sku, string nombre, decimal precio) : this(sku, nombre, precio, 0)
    {
    }

    public Producto(string sku, string nombre) : this(sku, nombre, 0m, 0)
    {
    }

    public decimal ValorInventario()
    {
        throw new NotImplementedException("Por favor implementa ValorInventario()");
    }
}
