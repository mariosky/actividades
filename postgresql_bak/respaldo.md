### Como respaldar una base de datos de PostgreSQL utilizando `pg_dump`

Para hacer un respaldo debemos tener los privilegios necesaros para leer
toda la información de la base de datos. Para no tener problemas,
vamos a realizar esta operación como el usuario `postgres`: 

```
sudo su - postgres pg_dump nombre_base_de_datos > nombre_de_archivo_de_respaldo
```

