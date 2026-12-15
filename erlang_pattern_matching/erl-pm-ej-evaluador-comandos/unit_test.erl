-module(cuenta_tests).
-include_lib("eunit/include/eunit.hrl").

all_test_() ->
    [
        {"depositar suma al saldo y conserva el resto de campos", fun() ->
            Cuenta = #{saldo => 100, activa => true, titular => "Ana"},
            ?assertEqual({ok, #{saldo => 150, activa => true, titular => "Ana"}}, cuenta:aplicar(Cuenta, {depositar, 50}))
        end},
        {"retirar descuenta cuando hay fondos suficientes", fun() ->
            Cuenta = #{saldo => 100, activa => true},
            ?assertEqual({ok, #{saldo => 60, activa => true}}, cuenta:aplicar(Cuenta, {retirar, 40})),
            ?assertEqual({ok, #{saldo => 0, activa => true}}, cuenta:aplicar(Cuenta, {retirar, 100}))
        end},
        {"retirar rechaza cuando no hay fondos suficientes", fun() ->
            Cuenta = #{saldo => 100, activa => true},
            ?assertEqual({error, fondos_insuficientes}, cuenta:aplicar(Cuenta, {retirar, 101}))
        end},
        {"rechaza montos cero o negativos en depósito y retiro", fun() ->
            Cuenta = #{saldo => 100, activa => true},
            ?assertEqual({error, monto_invalido}, cuenta:aplicar(Cuenta, {depositar, 0})),
            ?assertEqual({error, monto_invalido}, cuenta:aplicar(Cuenta, {depositar, -10})),
            ?assertEqual({error, monto_invalido}, cuenta:aplicar(Cuenta, {retirar, 0})),
            ?assertEqual({error, monto_invalido}, cuenta:aplicar(Cuenta, {retirar, -5}))
        end},
        {"cuenta inactiva rechaza cualquier comando", fun() ->
            Inactiva = #{saldo => 100, activa => false},
            ?assertEqual({error, cuenta_inactiva}, cuenta:aplicar(Inactiva, {depositar, 50})),
            ?assertEqual({error, cuenta_inactiva}, cuenta:aplicar(Inactiva, desactivar))
        end},
        {"aplicar_todos/2 ejecuta una secuencia válida de comandos", fun() ->
            Cuenta = #{saldo => 100, activa => true},
            Comandos = [{depositar, 50}, {retirar, 30}, desactivar],
            ?assertEqual({ok, #{saldo => 120, activa => false}}, cuenta:aplicar_todos(Cuenta, Comandos)),
            ?assertEqual({ok, Cuenta}, cuenta:aplicar_todos(Cuenta, []))
        end},
        {"aplicar_todos/2 se detiene inmediatamente en el primer error", fun() ->
            Cuenta = #{saldo => 100, activa => true},
            Comandos = [{depositar, 20}, desactivar, {depositar, 10}],
            ?assertEqual({error, cuenta_inactiva}, cuenta:aplicar_todos(Cuenta, Comandos))
        end}
    ].
