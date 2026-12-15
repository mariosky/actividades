defmodule RespuestaTest do
  use ExUnit.Case

  test "mensaje/1 formatea respuestas exitosas {:ok, valor}" do
    assert Respuesta.mensaje({:ok, 200}) == "Éxito: 200"
    assert Respuesta.mensaje({:ok, "guardado"}) == "Éxito: guardado"
  end

  test "mensaje/1 maneja el caso específico :no_encontrado" do
    assert Respuesta.mensaje({:error, :no_encontrado}) == "Recurso no encontrado"
  end

  test "mensaje/1 formatea otros motivos de error" do
    assert Respuesta.mensaje({:error, :timeout}) == "Error: timeout"
    assert Respuesta.mensaje({:error, "sin conexión"}) == "Error: sin conexión"
  end

  test "extraer/2 devuelve el valor cuando es {:ok, valor}" do
    assert Respuesta.extraer({:ok, "Ana"}, "Anónimo") == "Ana"
    assert Respuesta.extraer({:ok, nil}, "Defecto") == nil
  end

  test "extraer/2 devuelve el valor por defecto cuando es {:error, _}" do
    assert Respuesta.extraer({:error, :vacio}, "Anónimo") == "Anónimo"
  end

  test "mismo_valor?/2 compara correctamente valores iguales y distintos" do
    assert Respuesta.mismo_valor?(:ok, :ok) == true
    assert Respuesta.mismo_valor?({1, 2}, {1, 2}) == true
    assert Respuesta.mismo_valor?(10, 20) == false
  end
end
