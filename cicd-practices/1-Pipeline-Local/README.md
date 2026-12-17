# Práctica 1: Pipeline de CI/CD Local con Git Hooks y Docker

## Objetivo
Construir un **pipeline de Integración y Despliegue Continuo (CI/CD)** completamente local, sin depender de servicios externos como GitHub Actions, GitLab CI o Jenkins. Verás cómo, con un simple `git push`, se dispara automáticamente una secuencia de build, tests y despliegue de un contenedor Docker.

Al terminar comprenderás **qué hace realmente un sistema de CI/CD por dentro**: no es magia, son scripts que se ejecutan en respuesta a un evento.

## Conceptos Clave
- **CI (Integración Continua):** Práctica de integrar cambios al código frecuentemente, validándolos automáticamente con tests para detectar errores cuanto antes.
- **CD (Despliegue Continuo):** Cada cambio que pasa los tests se despliega automáticamente, sin intervención manual.
- **Pipeline:** Una secuencia de etapas (checkout → build → test → deploy). Si una etapa falla, las siguientes no se ejecutan.
- **Repositorio Bare (`--bare`):** Un repositorio Git sin directorio de trabajo, pensado para recibir `push`. Es lo que usan internamente servicios como GitHub.
- **Git Hook (`post-receive`):** Un script que Git ejecuta automáticamente después de recibir un `push`. Es el "trigger" que dispara nuestro pipeline.
- **Tests Unitarios:** Pruebas automáticas que validan funciones individuales del código. Aquí actúan como **gate** (compuerta): si fallan, el deploy se aborta.
- **Rollback por inacción:** Si el pipeline falla en alguna etapa, el contenedor antiguo sigue corriendo. La versión rota nunca llega a producción.

## Arquitectura del Pipeline

```
[Alumno] --git push--> [Repo Bare] --(post-receive)--> [Pipeline]
                                                          |
                                          .---------------+---------------.
                                          |                               |
                                       1. Checkout                    2. Build
                                          |                               |
                                          v                               v
                                      Codigo en          --->     Imagen Docker
                                      directorio temp                    |
                                                                         v
                                                                   3. Tests (pytest)
                                                                         |
                                                                  ¿Pasaron?
                                                                  /        \
                                                                NO          SI
                                                                |           |
                                                            ABORTAR    4. Deploy
                                                                       (docker run)
```

## Archivos de la Práctica

```
1-Pipeline-Local/
├── README.md                # Esta guia
├── app/                     # Codigo de la aplicacion
│   ├── app.py               # Servidor web Flask
│   ├── calculadora.py       # Modulo con la logica a probar
│   ├── test_calculadora.py  # Tests unitarios con pytest
│   ├── requirements.txt     # Dependencias Python
│   └── Dockerfile           # Receta de la imagen
└── hooks/
    └── post-receive         # El pipeline (script bash)
```

### Sobre la aplicación
Es un servidor Flask muy sencillo (`app.py`) que muestra los resultados de tres operaciones aritméticas implementadas en `calculadora.py`. Las funciones de la calculadora son las que vamos a **testear**.

### Sobre el pipeline (`hooks/post-receive`)
Es un script bash de ~30 líneas con cuatro etapas claramente delimitadas. Léelo antes de empezar — entender ese script **es el objetivo principal de la práctica**.

## Prerrequisitos
- Docker instalado y corriendo (`docker ps` debe funcionar sin error).
- Git instalado.

## Instrucciones

### 1. Crear el repositorio bare (servidor Git local)
Esto simula el "servidor remoto" al que harás `push`. No es más que una carpeta.

```bash
git init --bare --initial-branch=main ~/cicd-repo.git
```

**Explicación:** `--bare` crea un repo sin árbol de trabajo (solo metadatos), pensado para recibir `push`. `--initial-branch=main` fija el nombre de la rama por defecto. Lo guardamos en tu home para que sea fácil de localizar.

### 2. Instalar el hook que dispara el pipeline
Copia el script `post-receive` al directorio de hooks del repo bare y dale permisos de ejecución.

```bash
# Desde la carpeta de la practica
cp hooks/post-receive ~/cicd-repo.git/hooks/post-receive
chmod +x ~/cicd-repo.git/hooks/post-receive
```

**Explicación:** Git busca scripts dentro de `hooks/` y los ejecuta automáticamente en eventos específicos. `post-receive` se dispara *después* de cada `push` exitoso.

### 3. Crear el repositorio de trabajo (cliente)
Ahora actúa como un desarrollador: clona el repo bare a otra carpeta, copia el código de la app y haz tu primer `push`.

```bash
cd ~
git clone ~/cicd-repo.git mi-app
cd mi-app

# Copia el codigo de la app desde la practica (ajusta la ruta si es necesario)
cp -r ~/DevOps/administracion-de-servidores/cicd-practices/1-Pipeline-Local/app .

git add .
git commit -m "Version inicial de la app"
git push origin main
```

**Lo que verás:** justo después del `push`, en la misma terminal, aparecerán los logs del pipeline: el build de Docker, la salida de pytest, y finalmente el despliegue del contenedor. Esto sucede porque el hook `post-receive` se ejecuta en el lado del servidor (en este caso, tu propia máquina) y su salida se reenvía al cliente.

### 4. Verificar el despliegue

```bash
docker ps                      # Veras el contenedor 'mi-app' corriendo
curl http://localhost:8080     # Devuelve el HTML de la app
```

También puedes abrir `http://localhost:8080` en el navegador.

### 5. Hacer un cambio y ver el pipeline en acción
Modifica algo visible en `app.py` (por ejemplo, cambia el `<h1>`):

```bash
# En ~/mi-app/app/
# Edita app.py, cambia el titulo a algo como "Mi Pipeline Funciona"

git add app/app.py
git commit -m "Cambio de titulo"
git push origin main
```

Verás otra vez los logs del pipeline. Refresca el navegador y el cambio aparecerá: **el ciclo CI/CD se completó automáticamente**.

## Desafíos

### Desafío 1: Romper un test a propósito
Modifica `app/test_calculadora.py` para que un test sea incorrecto:

```python
def test_sumar():
    assert sumar(2, 3) == 999   # Antes era 5
```

Haz commit y push. **¿Qué sucede?** El pipeline aborta en la etapa 3 (tests), nunca llega al deploy, y el contenedor anterior sigue corriendo intacto. Verifícalo con `curl http://localhost:8080`.

Esto demuestra el valor de los tests automáticos en CI/CD: actúan como red de seguridad.

### Desafío 2: Agregar una nueva función con su test
1. Agrega una función `dividir(a, b)` en `calculadora.py`.
2. Escribe tests para ella en `test_calculadora.py`, incluyendo el caso división por cero.
3. Úsala en `app.py` para mostrar un nuevo resultado.
4. Haz commit y push, observa el pipeline completo pasando con un test más.

### Desafío 3: Agregar una etapa de "linter"
Antes de los tests, añade en `post-receive` una etapa que ejecute un linter (por ejemplo `flake8` o `pyflakes`) dentro del contenedor. Si encuentra errores de estilo, el pipeline debe abortar.

## Limpieza

Cuando termines la práctica:

```bash
# Detener y eliminar el contenedor desplegado
docker rm -f mi-app

# Eliminar la imagen
docker rmi mi-app:latest

# Eliminar el repo bare y el clon de trabajo
rm -rf ~/cicd-repo.git ~/mi-app
```
