defmodule Cuenta do
  def aplicar(%{activa: false}, _comando), do: {:error, :cuenta_inactiva}

  def aplicar(%{saldo: s, activa: true} = cuenta, {:depositar, monto}) when monto > 0 do
    {:ok, %{cuenta | saldo: s + monto}}
  end

  def aplicar(%{activa: true}, {:depositar, monto}) when monto <= 0 do
    {:error, :monto_invalido}
  end

  def aplicar(%{activa: true}, {:retirar, monto}) when monto <= 0 do
    {:error, :monto_invalido}
  end

  def aplicar(%{saldo: s, activa: true}, {:retirar, monto}) when monto > s do
    {:error, :fondos_insuficientes}
  end

  def aplicar(%{saldo: s, activa: true} = cuenta, {:retirar, monto}) do
    {:ok, %{cuenta | saldo: s - monto}}
  end

  def aplicar(%{activa: true} = cuenta, :desactivar) do
    {:ok, %{cuenta | activa: false}}
  end

  def aplicar_todos(cuenta, []), do: {:ok, cuenta}

  def aplicar_todos(cuenta, [comando | resto]) do
    case aplicar(cuenta, comando) do
      {:ok, nueva_cuenta} -> aplicar_todos(nueva_cuenta, resto)
      {:error, motivo} -> {:error, motivo}
    end
  end
end
