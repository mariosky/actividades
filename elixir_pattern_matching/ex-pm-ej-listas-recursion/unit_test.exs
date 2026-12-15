defmodule ListasTest do
  use ExUnit.Case

  test "primero/1 devuelve :vacia para lista vacía" do
    assert Listas.primero([]) == :vacia
  end

  test "primero/1 devuelve {:ok, cabeza} para listas no vacías" do
    assert Listas.primero([10, 20, 30]) == {:ok, 10}
    assert Listas.primero([:unico]) == {:ok, :unico}
  end

  test "longitud/1 cuenta correctamente lista vacía y con elementos" do
    assert Listas.longitud([]) == 0
    assert Listas.longitud([:a, :b, :c]) == 3
  end

  test "sumar_pares/1 suma solo los elementos pares" do
    assert Listas.sumar_pares([1, 2, 3, 4, 6]) == 12
  end

  test "sumar_pares/1 devuelve 0 en listas vacías o sin pares" do
    assert Listas.sumar_pares([]) == 0
    assert Listas.sumar_pares([1, 3, 5, 7]) == 0
  end

  test "sumar_pares/1 maneja enteros negativos pares" do
    assert Listas.sumar_pares([-4, -3, 2, 5]) == -2
  end
end
