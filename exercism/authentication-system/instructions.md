# Instrucciones

El sistema de autenticación que viste por última vez en el ejercicio `developer-privileges` necesita atención. Te asignaron limpiar el código. Este trabajo no solo facilitará el mantenimiento futuro, también permitirá detectar y corregir algunas vulnerabilidades de seguridad.

## 1. Marca como `const` los campos y propiedades apropiados

Esta es una tarea de refactorización. Agrega el modificador `const` a los miembros de `Authenticator` o `Identity` que consideres apropiados.

## 2. Marca como `readonly` los campos apropiados

Esta es una tarea de refactorización. Agrega el modificador `readonly` a los campos de la clase `Authenticator` o del struct `Identity` que consideres apropiados.

## 3. Asegura que la clase no pueda cambiar una vez creada

Quita el accesor `set` o hazlo `private` en cualquier propiedad apropiada de la clase `Authenticator` o del struct `Identity`.

## 4. Asegura que no se pueda alterar el administrador

Actualmente el campo de identidad del administrador se regresa mediante `Admin`. Eso no es ideal, porque quien llama puede modificar ese valor. Encuentra una forma de impedir que se alteren los datos del administrador dentro del objeto `Authenticator`.

## 5. Asegura que no se pueda alterar la información de los desarrolladores

Actualmente el diccionario que contiene las identidades privilegiadas de desarrolladores codificadas de forma fija se regresa mediante `GetDevelopers()`. Eso no es ideal, porque quien llama puede modificar el diccionario. Encuentra una forma de impedir que se altere la información de los desarrolladores dentro del objeto `Authenticator`.
