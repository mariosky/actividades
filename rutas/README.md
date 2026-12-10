# Rutas de Prueba para Protoboard

Tres rutas JSON listas para cargar en Protoboard (vía `python manage.py import_course` o el botón **Upload JSON** en el Course Builder) diseñadas para validar las reglas de **precondición**, **rollup** y **secuenciado adaptativo**.

## 1. `ruta_01_secuencial_basica.json`
- **Qué prueba:** secuencia estricta paso a paso (`disabled`), límite de intentos (`attempt_limit: 3` en el quiz) y desbloqueo de contenedor por rollup (`completed IF All completed`).
- **Comportamiento esperado:**
  1. Al entrar, solo está habilitado el **Video: Constructores en C#**; la lectura, el quiz y el Módulo 2 aparecen deshabilitados.
  2. Al completar el video → se habilita la lectura; al completar la lectura → se habilita el quiz.
  3. Al completar el quiz → el **Módulo 1** pasa a `completed` por rollup y desbloquea automáticamente el **Módulo 2** (*Annalyn* → *Ensamblaje de autos*).

## 2. `ruta_02_adaptativa_remedial.json`
- **Qué prueba:** ramificación adaptativa con `skip`, evaluación sobre `num_attempts` + `objective_measure`, `mode: any` y rollup `completed IF Any completed` + `completed IF AT LEAST 2 COUNT completed`.
- **Comportamiento esperado:**
  1. Al inicio solo aparece el **Quiz Diagnóstico** (Módulo 2 está en `skip`, Módulo 3 está `disabled`).
  2. **Camino A (calificación ≥ 80):** el Módulo 2 permanece en `skip` (no estorba el avance ni el rollup del curso) y el **Módulo 3** se habilita directo.
  3. **Camino B (calificación < 80):** aparece el **Módulo 2: Refuerzo Remedial**. Con completar **cualquiera** de las 2 lecturas (`Any completed`), Módulo 2 se completa y desbloquea el **Módulo 3**.
  4. En el **Módulo 3**, el alumno completa el módulo al resolver **2 de los 3** ejercicios de C# (`AT LEAST 2 COUNT completed`).

## 3. `ruta_03_rollup_y_barrera.json`
- **Qué prueba:** `AT LEAST 2 COUNT completed`, barrera **`stopForwardTraversal`** y **`AT LEAST 0.5 PERCENT completed`**.
- **Comportamiento esperado:**
  1. Al inicio el Módulo 1 muestra los 4 ejercicios IMDB, el Módulo 2 detiene el árbol (`stopForwardTraversal`) y el **Módulo 3 ni siquiera se muestra**.
  2. Al resolver 2 de los 4 ejercicios IMDB → Módulo 1 se marca `completed`, se levanta la barrera del Módulo 2 y aparece el Módulo 3.
  3. En el Módulo 3 basta completar 1 de 2 ejercicios (`0.5 PERCENT`) para marcarlo `completed`.

## Cómo cargarlas en Protoboard
```bash
cd /Users/mario/work/software/protoboard
source venv/bin/activate

# 1) Asegurar actividades cargadas en PostgreSQL
python manage.py import_activities /Users/mario/work/teaching/actividades
python manage.py import_activities /Users/mario/work/teaching/actividades/exercism_spanish

# 2) Importar las 3 rutas como cursos publicados de tu usuario
python manage.py import_course /Users/mario/work/teaching/actividades/rutas --author Mario
```
