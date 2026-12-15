defmodule Respuesta do
  def mensaje({:ok, valor}), do: "Éxito: #{valor}"
  def mensaje({:error, :no_encontrado}), do: "Recurso no encontrado"
  def mensaje({:error, motivo}), do: "Error: #{motivo}"

  def extraer({:ok, valor}, _defecto), do: valor
  def extraer({:error, _}, defecto), do: defecto

  def mismo_valor?(x, x), do: true
  def mismo_valor?(_, _), do: false
end
