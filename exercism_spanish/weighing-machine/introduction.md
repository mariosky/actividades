# Introducción

## Propiedades

Una propiedad en C# es un miembro de una clase que proporciona acceso a datos dentro de esa clase.
Quien la usa puede asignar o recuperar el dato. Las propiedades pueden ser autoimplementadas o usar un campo de respaldo. Se componen de un accesor `set` y/o un accesor `get`.
En otros lenguajes, un "mutator" equivale aproximadamente a un accesor `set` y un "accessor" equivale aproximadamente a un accesor `get`, aunque la sintaxis es distinta.

Al asignar una propiedad, el valor de entrada puede validarse, formatearse o manipularse de otra manera. En general, puede ejecutarse cualquier operación disponible para el código de la clase.

De forma similar, al recuperar una propiedad, los datos pueden calcularse o formatearse, y también puede ejecutarse cualquier operación disponible para la clase.

Las propiedades tienen modificadores de acceso, como `public` o `private`, igual que otros miembros de clase. Sin embargo, el accesor `set` puede tener un nivel de acceso independiente del accesor `get`, y viceversa. Una propiedad no tiene que tener ambos accesores; puede tener solo uno.

La sintaxis básica para expresar propiedades puede tomar dos formas:

### Propiedades con campo de respaldo

```csharp
private int myField;
public int MyProperty
{
    get { return myField; }
    set { myField = value; }
}
```

### Propiedades autoimplementadas

```csharp
public int MyProperty { get; private set; } = 42;
```

La inicialización es opcional.
