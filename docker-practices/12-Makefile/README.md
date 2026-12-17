# Práctica 12: Automatización con Makefile

## Objetivo
Dejar de escribir comandos largos y repetitivos de Docker, agrupándolos en tareas reutilizables con `make`.

## Conceptos Clave
- **`Makefile`:** Archivo que define *targets* (tareas) que se ejecutan con `make <target>`.
- **Variables:** `IMAGE ?= miapp:latest` define un valor por defecto que se puede sobrescribir: `make build IMAGE=otra:1.0`.
- **Dependencias entre tareas:** `run: build` hace que `make run` ejecute primero `build`.
- **`.PHONY`:** Indica que los targets son tareas y no archivos.
- **Importante:** Las líneas de comandos dentro de un target deben empezar con un **tabulador**, no con espacios.

## Archivos de la Práctica
- **`Dockerfile`** e **`index.html`**: Una página estática servida con Nginx.
- **`Makefile`**: Tareas `build`, `run`, `stop`, `push` y `clean`.

## Instrucciones

### 1. Revisar el Makefile
```makefile
IMAGE ?= miapp:latest
NAME  ?= miapp
PORT  ?= 8080

build:
	docker build -t $(IMAGE) .

run: build
	docker run -d --rm -p $(PORT):80 --name $(NAME) $(IMAGE)
```

### 2. Construir y ejecutar
```bash
make run
```
Visita `http://localhost:8080`. Un solo comando construyó la imagen y levantó el contenedor.

### 3. Cambiar variables sin editar el archivo
```bash
make stop
make run PORT=9090 IMAGE=miapp:2.0
```

### 4. Detener y limpiar
```bash
make clean
```

### 5. Publicar (opcional)
`make push` sube la imagen a un registry. Para eso `IMAGE` debe incluir tu usuario o registro, por ejemplo `make push IMAGE=ghcr.io/tu-usuario/miapp:1.0` (consulta la práctica 13).

## Desafío
Agrega un target `logs` que muestre los logs del contenedor y un target `shell` que abra una terminal dentro de él.
