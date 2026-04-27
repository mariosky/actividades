# Instrucciones

La dirección empezó a aplicar principios darwinianos al proyecto de autos a control remoto. El equipo de desarrollo se dividió en dos grupos, _Red_ y _Blue_, y a cada uno se le encargó mejorar el diseño de forma independiente. No necesitan preocuparse por las decisiones del otro equipo.

Te pidieron revisar el código y encontrar la mejor forma de combinar ambos esfuerzos con fines de prueba.

## 1. Encuentra una forma más apropiada de aislar el código de ambos equipos

Usa `namespaces` para expresar mejor la intención del código.

Actualmente, tipos importantes como `Motor` y `Telemetry`, sin contar `RemoteControlCar`, están anidados dentro de una clase estática contenedora llamada `<Color>RemoteControlCarTeam`. El único propósito de esa clase es permitir que tipos con el mismo nombre coexistan en el programa. Esa intención se expresa mejor usando un `namespace`. Verás además que, para este propósito, un `namespace` tiene ventajas frente a una `static class`.

## 2. Simplifica el sistema de nombres

Aunque la dirección insiste en que los equipos deben llamarse `RedRemoteControlCarTeam` y `BlueRemoteControlCarTeam` en las definiciones, esos nombres son incómodos al referirse a ellos. Encuentra una forma de usar los identificadores cortos `Red` y `Blue` al construir los autos.
