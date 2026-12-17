FROM alpine:3.20

# ARG: existe solo durante el build
ARG APP_VERSION=1.0

# ENV: persiste en la imagen y está disponible al ejecutar el contenedor
ENV VERSION=$APP_VERSION

CMD ["sh", "-c", "echo \"Versión de la app: $VERSION\""]
