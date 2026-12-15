-module(cuenta).
-export([aplicar/2, aplicar_todos/2]).

aplicar(_Cuenta, _Comando) ->
    error(not_implemented).

aplicar_todos(_Cuenta, _Comandos) ->
    error(not_implemented).
