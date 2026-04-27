# Introducción

## Fechas y horas

Un `DateTime` en C# es un objeto inmutable que contiene tanto información de fecha como de hora. Las instancias de `DateTime` se manipulan llamando sus métodos. Una vez que se construye un `DateTime`, su valor no puede cambiar. Cualquier método que parezca modificarlo en realidad regresa un nuevo `DateTime`.

La representación textual de fechas y horas depende de la _culture_. Considera un `DateTime` con fecha 28 de marzo de 2019 y hora 14:30:59. Si conviertes ese `DateTime` a `string` usando la cultura `en-US` (inglés estadounidense), obtendrás `"3/28/19 2:30:59 PM"`. Si usas la cultura `fr-BE` (francés de Bélgica), el mismo código regresará un valor distinto: `"28/03/19 14:30:59"`.

Es importante entender qué métodos de `DateTime` dependen de la cultura actual. En general, cualquier método de `DateTime` que trabaje con `string`, ya sea como entrada o como salida, dependerá de la cultura activa.
