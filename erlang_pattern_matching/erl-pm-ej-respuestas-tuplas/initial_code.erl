-module(respuesta).
-export([mensaje/1, extraer/2, mismo_valor/2]).

mensaje(_Resultado) ->
    error(not_implemented).

extraer(_Resultado, _Defecto) ->
    error(not_implemented).

mismo_valor(_A, _B) ->
    error(not_implemented).
