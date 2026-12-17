# Práctica 13: Publicación de Imágenes y CI/CD con GitHub Actions

## Objetivo
Cerrar el ciclo de trabajo con contenedores: publicar una imagen en un **registry** y automatizar su construcción y publicación en cada cambio del repositorio.

## Conceptos Clave
- **Registry:** Servicio donde se almacenan imágenes (Docker Hub, GitHub Container Registry `ghcr.io`, etc.).
- **Tag:** Etiqueta de una imagen. El nombre completo es `registry/usuario/imagen:tag`.
- **Token de acceso:** Credencial para autenticarte sin usar tu contraseña.
- **CI/CD con GitHub Actions:** Un *workflow* en `.github/workflows/` que construye y publica la imagen automáticamente.

## Requisitos
- Una cuenta de GitHub.
- La imagen de la práctica 8 (`8-MultiStage`) o la de la práctica 12.

## Parte 1: Publicar a mano en GitHub Container Registry

### 1. Crear un token
En GitHub: **Settings → Developer settings → Personal access tokens → Tokens (classic)**. Crea uno con el permiso `write:packages` y guárdalo.

### 2. Iniciar sesión
```bash
export GITHUB_USER=tu-usuario
export CR_PAT=<tu_token>
echo $CR_PAT | docker login ghcr.io -u $GITHUB_USER --password-stdin
```

### 3. Etiquetar y subir la imagen
```bash
docker tag mi-react-app ghcr.io/$GITHUB_USER/mi-react-app:1.0
docker push ghcr.io/$GITHUB_USER/mi-react-app:1.0
```

### 4. Descargarla desde otro equipo
```bash
docker pull ghcr.io/$GITHUB_USER/mi-react-app:1.0
docker run -d -p 8080:80 ghcr.io/$GITHUB_USER/mi-react-app:1.0
```
Si el paquete es privado, primero haz `docker login ghcr.io`. Para hacerlo público, cambia su visibilidad en la página del paquete en GitHub.

## Parte 2: Automatizarlo con GitHub Actions

Crea el archivo `.github/workflows/publish.yml` en la raíz de un repositorio que contenga el `Dockerfile` (ajusta `context` a la carpeta de la práctica):

```yaml
name: Publicar imagen

on:
  push:
    branches: [main]

permissions:
  contents: read
  packages: write

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Iniciar sesión en ghcr.io
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Construir y publicar
        uses: docker/build-push-action@v6
        with:
          context: ./docker-practices/8-MultiStage
          push: true
          tags: |
            ghcr.io/${{ github.repository_owner }}/mi-react-app:latest
            ghcr.io/${{ github.repository_owner }}/mi-react-app:${{ github.sha }}
```

**Puntos clave:**
- `secrets.GITHUB_TOKEN` lo crea GitHub automáticamente en cada ejecución; no necesitas guardar un token propio.
- Se publican dos tags: `latest` y el hash del commit (`github.sha`), que permite identificar exactamente qué versión es cada imagen.

### Probarlo
1. Haz *commit* y *push* a `main`.
2. Abre la pestaña **Actions** del repositorio y observa la ejecución.
3. Al terminar, verifica el paquete en la sección **Packages** de tu perfil.
4. Descarga la imagen con `docker pull` desde otro equipo.

## Desafío
Modifica el workflow para que solo se publique cuando se cree un *tag* de Git (por ejemplo `v1.0.0`) y use ese valor como tag de la imagen.

## Limpieza
Elimina el paquete desde su página en GitHub (**Package settings → Delete this package**) y las imágenes locales:
```bash
docker rmi ghcr.io/$GITHUB_USER/mi-react-app:1.0
```
