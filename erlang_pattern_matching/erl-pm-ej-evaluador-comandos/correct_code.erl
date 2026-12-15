-module(cuenta).
-export([aplicar/2, aplicar_todos/2]).

aplicar(#{activa := false}, _Comando) ->
    {error, cuenta_inactiva};
aplicar(#{saldo := S, activa := true} = Cuenta, {depositar, Monto}) when Monto > 0 ->
    {ok, Cuenta#{saldo := S + Monto}};
aplicar(#{activa := true}, {depositar, Monto}) when Monto =< 0 ->
    {error, monto_invalido};
aplicar(#{activa := true}, {retirar, Monto}) when Monto =< 0 ->
    {error, monto_invalido};
aplicar(#{saldo := S, activa := true}, {retirar, Monto}) when Monto > S ->
    {error, fondos_insuficientes};
aplicar(#{saldo := S, activa := true} = Cuenta, {retirar, Monto}) ->
    {ok, Cuenta#{saldo := S - Monto}};
aplicar(#{activa := true} = Cuenta, desactivar) ->
    {ok, Cuenta#{activa := false}}.

aplicar_todos(Cuenta, []) ->
    {ok, Cuenta};
aplicar_todos(Cuenta, [Comando | Resto]) ->
    case aplicar(Cuenta, Comando) of
        {ok, NuevaCuenta} -> aplicar_todos(NuevaCuenta, Resto);
        {error, Motivo}   -> {error, Motivo}
    end.
