-module(respuesta).
-export([mensaje/1, extraer/2, mismo_valor/2]).

mensaje({ok, Valor}) when is_integer(Valor) ->
    "Exito: " ++ integer_to_list(Valor);
mensaje({ok, Valor}) when is_list(Valor) ->
    "Exito: " ++ Valor;
mensaje({error, no_encontrado}) ->
    "Recurso no encontrado";
mensaje({error, Motivo}) when is_atom(Motivo) ->
    "Error: " ++ atom_to_list(Motivo).

extraer({ok, Valor}, _Defecto) ->
    Valor;
extraer({error, _}, Defecto) ->
    Defecto.

mismo_valor(X, X) ->
    true;
mismo_valor(_, _) ->
    false.
