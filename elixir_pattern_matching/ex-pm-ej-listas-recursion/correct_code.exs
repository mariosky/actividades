defmodule Listas do
  def primero([]), do: :vacia
  def primero([h | _]), do: {:ok, h}

  def longitud([]), do: 0
  def longitud([_ | t]), do: 1 + longitud(t)

  def sumar_pares([]), do: 0
  def sumar_pares([h | t]) when rem(h, 2) == 0, do: h + sumar_pares(t)
  def sumar_pares([_ | t]), do: sumar_pares(t)
end
