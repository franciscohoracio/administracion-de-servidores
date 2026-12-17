# Práctica 11: Variables y Argumentos en el Dockerfile

## Objetivo
Aprender a parametrizar imágenes usando `ARG` y `ENV`, y entender cuándo se usa cada uno.

## Conceptos Clave
- **`ARG`:** Variable disponible **solo durante el build**. Se define con `--build-arg` y no existe en el contenedor en ejecución (salvo que la copies a un `ENV`).
- **`ENV`:** Variable que se guarda en la imagen y está disponible **al ejecutar** el contenedor. Se puede sobrescribir con `-e` en `docker run`.
- **Patrón común:** `ARG` para recibir un valor al construir y `ENV` para conservarlo en la imagen.

| | `ARG` | `ENV` |
|---|---|---|
| Disponible al construir | Sí | Sí |
| Disponible al ejecutar | No | Sí |
| Se define con | `--build-arg` | `-e` / `--env` |

## Archivos de la Práctica
- **`Dockerfile`**: Declara `ARG APP_VERSION` y lo copia a `ENV VERSION`.

## Instrucciones

### 1. Construir con el valor por defecto
```bash
docker build -t app-con-arg .
docker run --rm app-con-arg
```
Salida: `Versión de la app: 1.0`

### 2. Construir cambiando el `ARG`
```bash
docker build --build-arg APP_VERSION=2.5 -t app-con-arg:2.5 .
docker run --rm app-con-arg:2.5
```
Salida: `Versión de la app: 2.5`

### 3. Sobrescribir el `ENV` al ejecutar
La variable `ENV` se puede cambiar sin reconstruir la imagen:
```bash
docker run --rm -e VERSION=9.9 app-con-arg:2.5
```
Salida: `Versión de la app: 9.9`

### 4. Inspeccionar las variables de la imagen
```bash
docker inspect --format='{{.Config.Env}}' app-con-arg:2.5
```
Verás `VERSION=2.5`, pero **no** `APP_VERSION`, porque el `ARG` no persiste.

## Limpieza
```bash
docker rmi app-con-arg app-con-arg:2.5
```
