-module(listas_tests).
-include_lib("eunit/include/eunit.hrl").

all_test_() ->
    [
        {"primero/1 devuelve vacia para lista vacía", fun() ->
            ?assertEqual(vacia, listas:primero([]))
        end},
        {"primero/1 devuelve {ok, H} para listas no vacías", fun() ->
            ?assertEqual({ok, 10}, listas:primero([10, 20, 30])),
            ?assertEqual({ok, unico}, listas:primero([unico]))
        end},
        {"longitud/1 cuenta correctamente lista vacía y con elementos", fun() ->
            ?assertEqual(0, listas:longitud([])),
            ?assertEqual(3, listas:longitud([a, b, c]))
        end},
        {"sumar_pares/1 suma solo los elementos pares", fun() ->
            ?assertEqual(12, listas:sumar_pares([1, 2, 3, 4, 6]))
        end},
        {"sumar_pares/1 devuelve 0 en listas vacías o sin pares", fun() ->
            ?assertEqual(0, listas:sumar_pares([])),
            ?assertEqual(0, listas:sumar_pares([1, 3, 5, 7]))
        end},
        {"sumar_pares/1 maneja enteros negativos pares", fun() ->
            ?assertEqual(-2, listas:sumar_pares([-4, -3, 2, 5]))
        end}
    ].
