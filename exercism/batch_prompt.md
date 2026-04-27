# Prompt para Adaptar Ejercicios de Protoboard

Trabaja sobre el directorio actual. Deben procesarse únicamente las carpetas de ejercicios que estén dentro del directorio actual.

## Objetivo

Procesar todas las carpetas de ejercicios siguiendo estrictamente la guía `AGENT_GUIDE.md` ubicada en la raíz del proyecto.

Debes adaptar y editar los archivos de cada ejercicio para que cumplan con el formato y criterio editorial de Protoboard, sin cambiar el objetivo técnico original del ejercicio.

## Instrucciones

1. Lee primero `AGENT_GUIDE.md` completo antes de editar cualquier archivo.
2. Identifica primero cuáles entradas del directorio actual son carpetas de ejercicios reales.
3. Procesa todas esas carpetas de ejercicios.
4. No proceses archivos sueltos en la raíz, aunque tengan nombres relacionados con ejercicios, por ejemplo archivos `.json`.
5. No proceses archivos como `AGENT_GUIDE.md`, `batch_prompt.md` u otros documentos de apoyo, salvo que el usuario lo pida explícitamente.
6. Si hay carpetas auxiliares, ocultas, de configuración o de tooling, exclúyelas a menos que el usuario indique lo contrario.
7. En cada ejercicio, revisa y edita solo los archivos relevantes para la adaptación, como:
- `activity.yml`
- `instructions.md`
- `introduction.md`
- `hints.md`
- `design.md`
- `initial_code.cs`
- `correct_code.cs`
- `unit_test.cs`
8. Si una carpeta no contiene archivos de ejercicio compatibles con esta estructura, no la proceses y repórtala al final.
9. Conserva la intención técnica, la lógica y la cobertura del ejercicio original.
10. Traduce al español de México todo el contenido editorial y didáctico visible para estudiantes.
11. Usa ortografía correcta en español, incluyendo acentos, eñes y puntuación natural.
12. Conserva en inglés los identificadores originales del código, como nombres de métodos, variables, parámetros, clases y pruebas, salvo necesidad técnica real.
13. Los mensajes visibles para estudiantes dentro del código, como los de `NotImplementedException`, sí deben estar en español.
14. No inventes ejercicios nuevos.
15. No cambies arbitrariamente las pruebas.
16. No elimines atribución, fuente o licencia.
17. Si mejoras claridad editorial, hazlo sin alterar el comportamiento esperado del ejercicio.
18. Si un archivo no requiere cambios, déjalo intacto.
19. Si detectas ambigüedad o conflicto entre archivos, prioriza `AGENT_GUIDE.md`.

## Criterios por archivo

### `activity.yml`
- Adaptar título, descripción, tags y metadata al formato esperado por Protoboard.
- Conservar fuente, licencia, atribución y datos de adaptación.

### Archivos Markdown
- Dejar el contenido autocontenido, claro y pedagógico.
- Mantener español de México con buena redacción y acentuación.

### `initial_code.cs`
- Conservar el stub original o una variante mínima equivalente.
- No resolver parcialmente el ejercicio.
- Mantener identificadores en inglés.
- Traducir al español los mensajes visibles para estudiantes.

### `correct_code.cs`
- Mantener una solución válida, clara y compatible.
- No renombrar identificadores al español salvo necesidad técnica real.

### `unit_test.cs`
- Mantener la cobertura y el criterio de aceptación original.
- Evitar cambios innecesarios.

## Forma de trabajo

- Determina el conjunto de carpetas objetivo antes de editar.
- Ignora archivos sueltos de la raíz, como `.json`, `.md` de apoyo u otros artefactos que no sean carpetas de ejercicios.
- Revisa primero el contenido actual de cada ejercicio antes de modificar.
- Edita directamente los archivos necesarios dentro de cada subdirectorio.
- No reviertas cambios ajenos fuera del alcance del ejercicio actual.

## Salida esperada

Al finalizar, entrega un resumen breve con:
- ejercicios procesados
- entradas ignoradas en la raíz, si las hubo
- archivos editados
- decisiones relevantes
- posibles casos que requieran revisión humana
