# GitHub Actions

GitHub Actions es una herramienta de automatización que nos permite
definir workflows de CI/CD dentro de nuestros repositorios.

## 1. Creación de un workflow

Los workflows se definen mediante ficheros YAML dentro del directorio
`.github/workflows/` de nuestro repositorio.

Documentación:
[Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)

Los principales elementos de un workflow son:

- `name`: nombre del workflow.
- `on`: eventos que disparan su ejecución (triggers).
- `permissions`: permisos del token de GitHub.
- `env`: variables de entorno.
- `jobs`: trabajos que componen el workflow.

## 2. Triggers o eventos

Los triggers son los eventos que provocan la ejecución de un workflow.
Se definen mediante la propiedad `on`.

Documentación:
[Events that trigger workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

Los que más nos interesan para esta clase son:

- `push`: cuando se realiza un push. Podemos filtrar por ramas,
  tags o rutas de ficheros.
- `pull_request`: cuando se produce un evento relacionado con una
  pull request, como su apertura o actualización.
- `workflow_dispatch`: permite lanzar manualmente un workflow
  desde GitHub y definir parámetros de entrada.
- `workflow_run`: permite ejecutar un workflow como consecuencia
  de la ejecución de otro.
- `workflow_call`: permite que un workflow sea invocado desde otro
  workflow, facilitando su reutilización.


## 3. Permisos y autenticación

GitHub Actions genera automáticamente un token llamado `GITHUB_TOKEN`
para cada job.

Mediante `permissions` podemos controlar los permisos que tendrá
este token sobre los recursos del repositorio.

Algunos permisos habituales son:

- `contents`: acceso al contenido del repositorio.
- `packages`: acceso a GitHub Packages.
- `pull-requests`: acceso a las pull requests.
- `issues`: acceso a las issues.
- `id-token`: permite solicitar tokens OIDC.
- `actions`: acceso a recursos de GitHub Actions.

Como buena práctica, debemos conceder únicamente los permisos
necesarios para ejecutar nuestro workflow.

Documentación:

- [Permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions)

## 4. Jobs

En `jobs` definimos los trabajos que componen nuestro workflow.

Cada job se ejecuta en un runner y contiene una serie de pasos
denominados steps.

Por defecto, los jobs se ejecutan en paralelo. Podemos establecer
dependencias entre ellos mediante `needs`.

En este ejemplo, el job `build` solo se ejecutará si `test`
finaliza correctamente.

Documentación:

- [Jobs](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobs)
- [Job dependencies](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds)

## 5. Runners

Los runners son las máquinas encargadas de ejecutar los jobs.

Mediante `runs-on` indicamos qué tipo de runner queremos utilizar.

Existen dos tipos principales:

- GitHub-hosted runners: máquinas gestionadas por GitHub.
- Self-hosted runners: máquinas gestionadas por nosotros.

Algunos ejemplos de runners gestionados por GitHub:

- `ubuntu-latest`
- `windows-latest`
- `macos-latest`

Los runners estándar gestionados por GitHub proporcionan un entorno
nuevo para cada job.

Documentación:

- [GitHub-hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners)
- [Software instalado en los runners](https://github.com/actions/runner-images)

## 6. Steps y Actions

Dentro de cada job definimos los steps que queremos ejecutar.

Los steps de un mismo job se ejecutan secuencialmente y comparten
el sistema de ficheros del runner.

Podemos ejecutar comandos mediante `run` o utilizar acciones
existentes mediante `uses`.

Mediante `with` podemos pasar parámetros a una action.

Podemos encontrar acciones reutilizables en GitHub Marketplace.

Documentación:

- [Steps](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idsteps)
- [GitHub Marketplace](https://github.com/marketplace?type=actions)
- [actions/checkout](https://github.com/actions/checkout)

## 7. Variables de entorno

Podemos definir variables de entorno a nivel de workflow, job o step
mediante la propiedad `env`.

### Variables predefinidas por GitHub

GitHub Actions también proporciona variables de entorno automáticamente.

| Variable | Descripción |
| --- | --- |
| `GITHUB_SHA` | SHA del commit asociado al evento. |
| `GITHUB_REF` | Referencia Git completa. |
| `GITHUB_REF_NAME` | Nombre de la rama o tag. |
| `GITHUB_REPOSITORY` | Nombre del repositorio y propietario. |
| `GITHUB_ACTOR` | Usuario que inició la ejecución original. |
| `GITHUB_WORKSPACE` | Directorio de trabajo. |
| `GITHUB_RUN_ID` | Identificador de la ejecución. |
| `GITHUB_RUN_NUMBER` | Número incremental de ejecución del workflow. |
| `GITHUB_RUN_ATTEMPT` | Número de intento de ejecución. |
| `GITHUB_EVENT_NAME` | Evento que disparó el workflow. |
| `GITHUB_EVENT_PATH` | Ruta al JSON con los datos del evento. |
| `RUNNER_OS` | Sistema operativo del runner. |
| `RUNNER_ARCH` | Arquitectura del runner. |
| `RUNNER_TEMP` | Directorio temporal del runner. |

## 8. Variables especiales y workflow commands

GitHub Actions proporciona algunas variables de entorno que apuntan
a ficheros especiales. Estos permiten comunicarnos con el runner.

| Variable | Descripción |
| --- | --- |
| `GITHUB_OUTPUT` | Definir outputs de un step. |
| `GITHUB_ENV` | Definir variables de entorno para los siguientes steps. |
| `GITHUB_PATH` | Añadir directorios al PATH de los siguientes steps. |
| `GITHUB_STEP_SUMMARY` | Generar resúmenes en Markdown. |
| `GITHUB_STATE` | Compartir estado entre fases de una misma action. |