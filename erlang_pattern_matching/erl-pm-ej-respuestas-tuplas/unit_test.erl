-module(respuesta_tests).
-include_lib("eunit/include/eunit.hrl").

all_test_() ->
    [
        {"mensaje/1 formatea respuestas exitosas {ok, Valor}", fun() ->
            ?assertEqual("Exito: 200", respuesta:mensaje({ok, 200})),
            ?assertEqual("Exito: guardado", respuesta:mensaje({ok, "guardado"}))
        end},
        {"mensaje/1 maneja el caso específico no_encontrado", fun() ->
            ?assertEqual("Recurso no encontrado", respuesta:mensaje({error, no_encontrado}))
        end},
        {"mensaje/1 formatea otros motivos de error", fun() ->
            ?assertEqual("Error: timeout", respuesta:mensaje({error, timeout})),
            ?assertEqual("Error: sin_permiso", respuesta:mensaje({error, sin_permiso}))
        end},
        {"extraer/2 devuelve el valor cuando es {ok, Valor}", fun() ->
            ?assertEqual("Ana", respuesta:extraer({ok, "Ana"}, "Anonimo")),
            ?assertEqual(undefined, respuesta:extraer({ok, undefined}, "Defecto"))
        end},
        {"extraer/2 devuelve el valor por defecto cuando es {error, _}", fun() ->
            ?assertEqual("Anonimo", respuesta:extraer({error, vacio}, "Anonimo"))
        end},
        {"mismo_valor/2 compara correctamente valores iguales y distintos", fun() ->
            ?assertEqual(true, respuesta:mismo_valor(ok, ok)),
            ?assertEqual(true, respuesta:mismo_valor({1, 2}, {1, 2})),
            ?assertEqual(false, respuesta:mismo_valor(10, 20))
        end}
    ].
