public class Producto
{
    public string Sku { get; }
    public string Nombre { get; }
    public decimal Precio { get; }
    public int Stock { get; }

    public Producto(string sku, string nombre, decimal precio, int stock)
    {
        if (string.IsNullOrWhiteSpace(sku))
        {
            throw new ArgumentException("El SKU es obligatorio.", nameof(sku));
        }

        if (string.IsNullOrWhiteSpace(nombre))
        {
            throw new ArgumentException("El nombre es obligatorio.", nameof(nombre));
        }

        if (precio < 0m)
        {
            throw new ArgumentOutOfRangeException(nameof(precio), "El precio no puede ser negativo.");
        }

        if (stock < 0)
        {
            throw new ArgumentOutOfRangeException(nameof(stock), "El stock no puede ser negativo.");
        }

        Sku = sku.Trim().ToUpperInvariant();
        Nombre = nombre.Trim();
        Precio = precio;
        Stock = stock;
    }

    public Producto(string sku, string nombre, decimal precio) : this(sku, nombre, precio, 0)
    {
    }

    public Producto(string sku, string nombre) : this(sku, nombre, 0m, 0)
    {
    }

    public decimal ValorInventario() => Precio * Stock;
}
