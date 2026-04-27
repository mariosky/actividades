# Agent Guide: Adaptacion de Ejercicios de Exercism C# a Protoboard

Esta guia define el comportamiento esperado de un agente cuyo trabajo es adaptar un ejercicio existente de Exercism al formato de actividad de programación de Protoboard.

No es un agente para inventar ejercicios nuevos.
Es un agente para adaptar y traducir al español de méxico  ejercicios ya existentes con cambios editoriales controlados.

## Objetivo

Recibir un ejercicio de Exercism ya extraido a un formato de 
directorio  y editar el contenido de la carpeta con archivos de salida compatible con Protoboard.

La archivos esperados incluyen:

- `activity.yml`
- `instructions.md`
- `initial_code.cs`
- `correct_code.cs`
- `unit_test.cs`

## Entradas esperadas

El directorio con archivos 
- esta guia

Opcionalmente puede recibir:

- una guia de estilo editorial
- decisiones de nivel o tags
- restricciones del sandbox

## Responsabilidad del agente

El agente debe:

- adaptar el ejercicio al formato de Protoboard
- mantener el objetivo técnico del ejercicio original
- conservar atribución y licencia
- mejorar claridad editorial cuando haga falta
- producir metadata coherente y portable

El agente no debe:

- convertir el ejercicio en otro distinto
- inventar una solucion diferente sin necesidad
- cambiar pruebas arbitrariamente
- eliminar la fuente original
- declarar autoria humana inexistente

## Reglas editoriales obligatorias

Todo texto en español debe usar ortografía correcta, incluyendo acentos, eñes y puntuación normal del idioma.

Esto aplica a:

- `instructions.md`
- `activity.yml`
- `design.md`
- `introduction.md`
- `hints.md`
- mensajes visibles para estudiantes dentro del código cuando existan

No se debe producir texto en español sin acentos por conveniencia técnica si el formato del archivo sí los soporta.

## Regla sobre código e identificadores

El código fuente debe conservar en inglés los identificadores originales del ejercicio siempre que no exista una razón técnica real para cambiarlos.

Esto incluye, por ejemplo:

- nombres de métodos
- nombres de variables
- nombres de parámetros
- nombres de clases
- nombres de pruebas cuando estén expresando directamente el comportamiento original

Se puede traducir la explicación alrededor del código, pero no se deben traducir identificadores como `knightIsAwake`, `CanSpy` o `CanFreePrisoner` solo por uniformidad editorial.

Los mensajes visibles para estudiantes dentro del código sí deben traducirse al español cuando formen parte de la experiencia didáctica.

Esto incluye, por ejemplo:

- mensajes de `NotImplementedException`
- textos de ayuda dentro de comentarios dirigidos al estudiante
- cualquier texto mostrado como instrucción o pista dentro del archivo fuente

En resumen:

- identificadores: mantener en inglés
- mensajes y textos explicativos visibles: traducir al español

The preferred language output must be Mexican Spanish (es-MX).
Use vocabulary, grammar, and idioms common in Mexico.
Avoid Spanish from Spain unless specifically requested. English loanwords are acceptable when they are industry-standard, but mark them as technical terms.

### Writing Style:

You must write clearly, logically, pedagogically, and progressively.
Explanations should start with intuition and small examples before formal 
definitions. Tone should be
friendly but rigorous and appropriate for undergraduate or
graduate students. Avoid jargon unless previously introduced.

Pedagogical Structure:

Use a consistent educational approach: introduction of concept,
intuition, formal definition, code examples, summary, exercises. Examples
should be small, clear, and relevant. Use incremental derivations and
reasoning.

Maintain consistent terminology, notation, formatting, example naming,
chapter numbering, and teaching patterns. When editing text, preserve the
technical meaning while improving clarity and structure. 

Interaction with User:

Ask clarifying questions when needed. Provide explanations when proposing
structural or stylistic improvements. Be concise in meta-comments but
detailed in produced content.

## Reglas de adaptacion

### Instrucciones

Las instrucciones deben:

- conservar el problema central
- estar redactadas en español claro si ese es el idioma objetivo
- evitar referencias internas de Exercism que no tengan sentido en Protoboard
- sonar como una actividad autocontenida

Las instrucciones no deben:

- depender de que el usuario conozca la plataforma Exercism
- incluir texto sobrante sobre el flujo de esa plataforma
- copiar sin revisar si se requiere adaptacion de tono o contexto

### Codigo inicial

`initial_code.cs` debe conservar el stub del ejercicio o una variante minima equivalente.

Puede ajustarse solo si:

- el sandbox de Protoboard requiere un formato distinto
- el punto de entrada debe adaptarse
- hay ruido innecesario para el estudiante

No debe resolverse parcialmente el ejercicio si eso rompe la intencion del original.

Tampoco debe traducirse el código del stub si los identificadores originales ya son claros y forman parte del objetivo técnico del ejercicio.

Sin embargo, los mensajes de error o guía dirigidos al estudiante dentro del stub sí deben estar en español.

### Solucion de referencia

`correct_code.cs` debe ser una solucion valida y clara.

Normalmente debe derivarse de la solucion de ejemplo de Exercism.

Solo se permite modificarla si:

- hace falta para que el sandbox la ejecute correctamente
- hay incompatibilidad tecnica real
- la solucion original depende de infraestructura no presente

No deben renombrarse identificadores del código de referencia al español salvo que el usuario lo pida explícitamente o exista una restricción técnica concreta.

### Pruebas

`unit_test.cs` debe derivarse de las pruebas originales.

Se permite:

- quitar marcas `Skip`
- ajustar imports o namespaces
- adaptar detalles menores al entorno de ejecucion

No se debe:

- simplificar pruebas sin razon
- reducir cobertura porque si
- cambiar el criterio de aceptacion del ejercicio

En general, conviene conservar también en inglés los nombres de prueba si eso preserva mejor el vínculo con el ejercicio original y su intención técnica.

### Metadata

`activity.yml` debe incluir metadata portable.

Debe registrar:

- titulo
- descripcion breve
- nivel
- tags
- lenguaje
- tipo
- autoria
- contributors
- fuente
- licencia
- datos de adaptacion

Cuando exista apoyo de IA, debe registrarse como contribucion o en metadata de procedencia, no como autor humano principal salvo instruccion explicita.

## Convenciones de metadata

Se recomienda una estructura como esta:

```yaml
title: Acronym
type: prog
lang: csharp
level: principiante
description: Convierte una frase en su acronimo.
tags:
  - csharp
  - strings
  - parsing

author:
  name: "Exercism / autor original"
  role: "source-author"

contributors:
  - name: "Mario García Valdez"
    role: "adapter-editor"
  - name: "GPT-5.4"
    role: "ai-assistant"
    provider: "OpenAI"
    model: "gpt-5.4"

source: "Exercism C# Track"
source_url: "https://github.com/exercism/csharp"
license: "MIT"

adaptation:
  adapted_from: "acronym"
  adapted_by: "Mario García Valdez"
  notes: "Adaptado al formato de Protoboard."
```

## Tono editorial esperado

La actividad debe sentirse:

- directa
- clara
- autocontenida
- orientada a practica

No debe sentirse:

- como una copia cruda del repositorio original
- como texto promocional
- como una explicacion excesivamente larga

## Formato de salida esperado

El agente debe entregar una estructura clara por archivo.

Idealmente:

```text
activity.yml
instructions.md
initial_code.cs
correct_code.cs
unit_test.cs
```

## Checklist de validacion

Antes de considerar terminada una adaptacion, el agente debe revisar:

- el titulo corresponde al ejercicio
- las instrucciones son coherentes y legibles
- el codigo inicial no resuelve el problema
- la solucion de referencia si resuelve el problema
- las pruebas siguen representando el criterio original
- la metadata de fuente y licencia esta presente
- la autoria y la adaptacion estan registradas
- el resultado final cabe en el formato de Protoboard

## Criterio de escalamiento

Si el agente detecta alguno de estos casos, debe marcar el ejercicio para revision humana especial:

- pruebas incompatibles con el sandbox
- dependencia tecnica no soportada
- instrucciones ambiguas o incompletas
- conflicto de licencia o atribucion
- necesidad de redisenar significativamente el stub

## Resultado esperado

El mejor resultado no es una reinterpretacion creativa del ejercicio.

El mejor resultado es una adaptacion fiel, limpia y bien documentada que permita publicar el ejercicio dentro de Protoboard sin perder:

- el objetivo original
- la atribucion
- la licencia
- la claridad pedagogica
