-module(listas).
-export([primero/1, longitud/1, sumar_pares/1]).

primero([]) -> vacia;
primero([H | _]) -> {ok, H}.

longitud([]) -> 0;
longitud([_ | T]) -> 1 + longitud(T).

sumar_pares([]) -> 0;
sumar_pares([H | T]) when H rem 2 =:= 0 -> H + sumar_pares(T);
sumar_pares([_ | T]) -> sumar_pares(T).
