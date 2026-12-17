# Práctica 10: Redes Personalizadas

## Objetivo
Comprender cómo se comunican los contenedores entre sí en Docker y por qué una **red personalizada** permite que se encuentren por nombre, algo que la red por defecto no hace.

## Conceptos Clave
- **Red `bridge` por defecto:** Todos los contenedores se conectan a ella si no indicas otra, pero **no** resuelven nombres entre sí (solo se ven por IP).
- **Red bridge definida por el usuario:** Incluye un DNS interno. Un contenedor puede llamar a otro simplemente por su **nombre** (`web`, `db`, etc.).
- **Aislamiento:** Los contenedores en redes distintas no se ven entre sí, lo cual sirve para separar servicios.
- **`docker network`:** Comando para crear, inspeccionar y eliminar redes.

## Instrucciones

### 1. Crear la red
```bash
docker network create mired
docker network ls
```

### 2. Levantar un servidor dentro de la red
```bash
docker run -d --name web --network mired nginx:stable-alpine
```

### 3. Comprobar la resolución de nombres
Desde otro contenedor en la misma red, haz ping y una petición HTTP usando el **nombre** `web`:
```bash
docker run --rm --network mired alpine ping -c 3 web
docker run --rm --network mired alpine wget -qO- http://web
```
Funciona porque el DNS interno de `mired` traduce `web` a la IP del contenedor.

### 4. Ver qué hay dentro de la red
```bash
docker network inspect mired
```
Busca la sección `Containers`: verás `web` con su IP asignada.

### 5. Comprobar el aislamiento
Un contenedor que **no** esté en `mired` no puede alcanzar a `web` por nombre:
```bash
docker run --rm alpine ping -c 2 web
```
Verás un error del tipo `bad address 'web'`.

## Desafío
Crea una segunda red `otra-red`, conecta a ella un contenedor `alpine` y verifica que no puede hacer ping a `web`. Después conecta `web` también a esa red con `docker network connect otra-red web` y vuelve a intentar.

## Limpieza
```bash
docker rm -f web
docker network rm mired otra-red
```
