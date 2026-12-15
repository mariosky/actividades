public class ProductoTests
{
    [Fact]
    public void Constructor_principal_normaliza_campos()
    {
        var p = new Producto(" kb-01 ", "  Teclado Mecánico ", 850m, 4);
        Assert.Equal("KB-01", p.Sku);
        Assert.Equal("Teclado Mecánico", p.Nombre);
        Assert.Equal(850m, p.Precio);
        Assert.Equal(4, p.Stock);
    }

    [Fact]
    public void Sobrecarga_tres_parametros_asigna_stock_cero()
    {
        var p = new Producto("ms-02", "Mouse", 250m);
        Assert.Equal("MS-02", p.Sku);
        Assert.Equal(250m, p.Precio);
        Assert.Equal(0, p.Stock);
    }

    [Fact]
    public void Sobrecarga_dos_parametros_asigna_precio_y_stock_cero()
    {
        var p = new Producto("hd-03", "SSD 1TB");
        Assert.Equal("HD-03", p.Sku);
        Assert.Equal(0m, p.Precio);
        Assert.Equal(0, p.Stock);
    }

    [Fact]
    public void Rechaza_sku_o_nombre_vacios()
    {
        Assert.Throws<ArgumentException>(() => new Producto("", "Mouse", 100m, 1));
        Assert.Throws<ArgumentException>(() => new Producto("MS-01", "   "));
    }

    [Fact]
    public void Rechaza_precio_o_stock_negativos()
    {
        Assert.Throws<ArgumentOutOfRangeException>(() => new Producto("MS-01", "Mouse", -10m, 1));
        Assert.Throws<ArgumentOutOfRangeException>(() => new Producto("MS-01", "Mouse", 10m, -1));
    }

    [Fact]
    public void Calcula_valor_total_del_inventario()
    {
        var p = new Producto("KB-01", "Teclado", 850m, 4);
        Assert.Equal(3400m, p.ValorInventario());

        var sinStock = new Producto("MS-02", "Mouse", 250m);
        Assert.Equal(0m, sinStock.ValorInventario());
    }
}
