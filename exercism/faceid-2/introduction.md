# Introducción

## Igualdad

Los tipos simples, como cadenas y tipos primitivos, normalmente se comparan con `==` y `!=`.

Los tipos por referencia, es decir, las instancias de clases, se comparan usando el método `Equals()` heredado de `Object`. Si tu objetivo es comprobar que dos objetos son exactamente la misma instancia, entonces basta con la implementación de `Object`. Si no, necesitas sobrescribir `object.Equals()`.

Si sabes que todas las instancias de tu clase se crean en un solo lugar, por ejemplo personajes de un juego o simulación, entonces la igualdad por referencia puede ser suficiente. Sin embargo, es muy común que se creen múltiples instancias de la misma entidad del mundo real, por ejemplo desde una base de datos, por entrada de usuario o por una solicitud web. En ese caso, deben compararse para igualdad los valores que identifican de manera única a la entidad. Por eso hay que sobrescribir `Equals()` y probar la igualdad de los miembros apropiados.

Un método `Equals()` sobrescrito contendrá pruebas de igualdad sobre miembros de tipos simples usando `==` y sobre miembros por referencia usando llamadas recursivas a `Equals()`.

La clase `Object` proporciona métodos apropiados para comparar dos objetos y detectar si son exactamente la misma instancia.

### `Object.GetHashCode()`

El método `Object.GetHashCode()` regresa un código hash en forma de entero de 32 bits. Ese código se usa en clases como `Dictionary<T>` y `HashSet<T>` para almacenar y recuperar objetos de manera eficiente.

La relación entre código hash e igualdad es la siguiente: si dos objetos son iguales, es decir, si `Equals()` regresa `true`, entonces `GetHashCode()` debe regresar el mismo valor para ambos. Lo contrario no necesariamente se cumple. No es simétrico. Que dos objetos tengan el mismo hashcode no significa que sean iguales. Puedes imaginar una búsqueda que primero va a una "cubeta" basada en el hash y después identifica el elemento concreto usando la prueba de igualdad.

La documentación de la API `HashCode` explica buenas formas de generar un código hash.

Los valores usados en la prueba de igualdad deben mantenerse estables mientras la colección hash siga en uso. Si agregas un objeto a la colección con cierto conjunto de valores y luego cambias esos valores, el hash ya no apuntará a la cubeta correcta. En la práctica, esto suele significar que el objeto debería ser inmutable. Otras estrategias pueden introducir trampas difíciles para mantenimiento.

## Conjuntos

Un conjunto es una colección de valores únicos. La implementación predeterminada en .NET es la clase `HashSet<T>`, que solo contiene valores únicos.
