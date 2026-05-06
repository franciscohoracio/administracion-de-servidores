# Índice de Prácticas de CI/CD

Bienvenido a las prácticas de Integración y Despliegue Continuo (CI/CD). Cada directorio contiene una lección autocontenida con un archivo `README.md` que explica en detalle los objetivos, comandos y conceptos clave.

Estas prácticas están diseñadas para ejecutarse **completamente en local**, sin depender de servicios externos como GitHub, GitLab o Jenkins. El objetivo es entender qué hace un pipeline de CI/CD por dentro antes de pasar a herramientas más complejas.

| # | Práctica | Objetivo Principal | Conceptos Clave | Directorio |
|:-:|:---|:---|:---|:---|
| 1 | **Pipeline Local con Git Hooks** | Construir un pipeline CI/CD completo (build → test → deploy) que se dispara con cada `git push` a un repo local. | `git hooks`, `post-receive`, repositorio bare, pytest, despliegue automatizado. | [1-Pipeline-Local](./1-Pipeline-Local/) |
