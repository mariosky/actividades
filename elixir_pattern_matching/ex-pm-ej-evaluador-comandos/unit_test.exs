defmodule CuentaTest do
  use ExUnit.Case

  test "depositar suma al saldo y conserva el resto de campos" do
    cuenta = %{saldo: 100, activa: true, titular: "Ana"}
    assert Cuenta.aplicar(cuenta, {:depositar, 50}) == {:ok, %{saldo: 150, activa: true, titular: "Ana"}}
  end

  test "retirar descuenta cuando hay fondos suficientes" do
    cuenta = %{saldo: 100, activa: true}
    assert Cuenta.aplicar(cuenta, {:retirar, 40}) == {:ok, %{saldo: 60, activa: true}}
    assert Cuenta.aplicar(cuenta, {:retirar, 100}) == {:ok, %{saldo: 0, activa: true}}
  end

  test "retirar rechaza cuando no hay fondos suficientes" do
    cuenta = %{saldo: 100, activa: true}
    assert Cuenta.aplicar(cuenta, {:retirar, 101}) == {:error, :fondos_insuficientes}
  end

  test "rechaza montos cero o negativos en depósito y retiro" do
    cuenta = %{saldo: 100, activa: true}
    assert Cuenta.aplicar(cuenta, {:depositar, 0}) == {:error, :monto_invalido}
    assert Cuenta.aplicar(cuenta, {:depositar, -10}) == {:error, :monto_invalido}
    assert Cuenta.aplicar(cuenta, {:retirar, 0}) == {:error, :monto_invalido}
    assert Cuenta.aplicar(cuenta, {:retirar, -5}) == {:error, :monto_invalido}
  end

  test "cuenta inactiva rechaza cualquier comando" do
    inactiva = %{saldo: 100, activa: false}
    assert Cuenta.aplicar(inactiva, {:depositar, 50}) == {:error, :cuenta_inactiva}
    assert Cuenta.aplicar(inactiva, :desactivar) == {:error, :cuenta_inactiva}
  end

  test "aplicar_todos/2 ejecuta una secuencia válida de comandos" do
    cuenta = %{saldo: 100, activa: true}
    comandos = [{:depositar, 50}, {:retirar, 30}, :desactivar]
    assert Cuenta.aplicar_todos(cuenta, comandos) == {:ok, %{saldo: 120, activa: false}}
    assert Cuenta.aplicar_todos(cuenta, []) == {:ok, cuenta}
  end

  test "aplicar_todos/2 se detiene inmediatamente en el primer error" do
    cuenta = %{saldo: 100, activa: true}
    comandos = [{:depositar, 20}, :desactivar, {:depositar, 10}]
    assert Cuenta.aplicar_todos(cuenta, comandos) == {:error, :cuenta_inactiva}
  end
end
