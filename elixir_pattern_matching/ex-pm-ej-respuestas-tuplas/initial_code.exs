defmodule Respuesta do
  def mensaje(_resultado) do
    raise "Por favor implementa Respuesta.mensaje/1"
  end

  def extraer(_resultado, _defecto) do
    raise "Por favor implementa Respuesta.extraer/2"
  end

  def mismo_valor?(_a, _b) do
    raise "Por favor implementa Respuesta.mismo_valor?/2"
  end
end
