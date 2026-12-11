---
title: "Git: Revert commit"
module: "CoE Devops"
source_html: "13.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Git: Revert commit[](13_Git%20Revert%20commit.md)

El propósito de este documento es servir de guía durante la realización de un reverso de un commit en un repositorio con Git. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y demás personal técnico que necesite hacer un: Reverso de un commit con Git, que implica primero hacer una rama temporal para el reverso y luego el mismo reverso en la rama principal..

## # CONTROL DE VERSIONES DEL DOCUMENTO[](13_Git%20Revert%20commit.md)

| VERSIÓN | FECHA | DESCRIPCIÓN | RESPONSABLE |
| --- | --- | --- | --- |
| 1.0 | 04/09/2023 | Versión inicial | Daniel Márquez |
| ​ |  |  |  |

## 1. PROPÓSITO[](13_Git%20Revert%20commit.md)

El propósito de este documento es servir de guía durante la realización de un reverso de un commit en un repositorio con Git.

### 1.1 Requisitos previos:[](13_Git%20Revert%20commit.md)

Antes de comenzar con el reverso de un commit en Git, se deben cumplir los siguientes requisitos:

#### a. Git:[](13_Git%20Revert%20commit.md)

Se debe de tener acceso al repositorio de Bitbucket con Git.

## 2. SITUACIÓN[](13_Git%20Revert%20commit.md)

Al desarrollar software, es común que diferentes equipos trabajen en diferentes características al mismo tiempo.
A veces, un equipo puede tener cambios listos para la producción, pero otro equipo necesita prioridad en su despliegue. 

En este caso, el equipo A tiene un entregable llamado “Feature A” listo para producción en la rama develop, pero, el equipo B necesita prioridad en su despliegue, ya que también tiene un entregable listo llamado “Feature B” y aún no está en la rama develop.

Para ello, el equipo A debe realizar una serie de acciones previas antes de que el equipo B despliegue.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/git-revert-commit/situation.png)

## 3. Primera acción: Cargar cambios en repositorios - Team A[](13_Git%20Revert%20commit.md)

El equipo A que se encuentra trabajando en su versión (1.0.1) a raíz de la versión base (1.0.0) debe mandar los cambios de su versión (1.0.1) a la rama develop con un commit. Esto dejará como versión base en develop la versión 1.0.1.

Los comandos a ejecutar para realizar la carga de cambios en los repositorios serían los siguientes:

1. 

Mensaje para guardar los cambios:
    - $ git commit -m "Mensaje descriptivo del cambio"
     - Utilizado para confirmar los cambios en el repositorio local de Git. Después de ejecutar este comando, los cambios se guardan en el repositorio local y están listos para ser enviados a un repositorio remoto (Bitbucket).

2. 

Carga de los cambios en el repositorio:
    - $ git push [UBICACION_REMOTO] develop
     - Utilizado para cargar contenido del repositorio local a un repositorio remoto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/git-revert-commit/action1.png)

## 4. Segunda acción: Generar rama temporal desde la versión a revertir - Team A[](13_Git%20Revert%20commit.md)

Luego debe crear una rama temporal de la nueva versión base (1.0.1) desde develop. 

Los comandos a ejecutar para realizar la creación de la rama temporal en los repositorios serían los siguientes:

1. 

Validar que se está en la rama develop:
    - $ git branch
     - Utilizado para validar en qué rama se está trabajando actualmente. El asterisco ( * ) indica en que rama se está actualmente.

```
```

```
```

| 1 2 3 4 | $ git branch     develop     * feature_A     main |
| --- | --- |

2. 

En caso de que al ejecutar el comando anterior, el asterisco ( * ) no se encuentre en la rama develop:
    - $ git checkout develop
     - Utilizado para cambiar la rama en la que se va a trabajar. 

3. 

Una vez validado que se está en la rama develop, se debe crear la rama localmente:
    - $ git checkout -b temp_revert
     - Utilizado para crear una nueva rama y cambiar a ella en un solo paso

4. 

Creada la rama se deben cargar los cambios al repositorio:
    - $ git push [UBICACION_REMOTO] temp_revert
     - Utilizado para cargar contenido del repositorio local a un repositorio remoto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/git-revert-commit/action2.png)

## 5. Tercera acción: Revertir a la versión anterior - Team A[](13_Git%20Revert%20commit.md)

Por último, debe realizar un reverso de los cambios en la rama develop, es decir, cambiar la versión de 1.0.1 a 1.0.0. Al realizar un reverso, cambiará inmediatamente a la versión anterior, manteniendo la versión 1.0.1 en el histórico en vez de eliminarlo.

Los comandos a ejecutar para realizar el reverso a la versión anterior en los repositorios serían los siguientes:

1. 

Validar que se está en la rama develop:
    - $ git branch
     - Utilizado para validar en qué rama se está trabajando actualmente. El asterisco ( * ) indica en que rama se está actualmente.

```
```

```
```

| 1 2 3 4 5 | $ git branch     develop     feature_A     * temp_revert     main |
| --- | --- |

2. 

En caso de que al ejecutar el comando anterior, el asterisco ( * ) no se encuentre en la rama develop:
    - $ git checkout develop
     - Utilizado para cambiar la rama en la que se va a trabajar. 

3. 

Una vez validado que se está en la rama develop:
    - $ git revert HEAD
     - Crea un nuevo commit que invierte los cambios introducidos por el último commit. Vuelve a la versión anterior.

4. 

Creada la rama se deben cargar los cambios al repositorio:
    - $ git push [UBICACION_REMOTO] develop
     - Utilizado para cargar contenido del repositorio local a un repositorio remoto. 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/git-revert-commit/action3.png)

## 6. Despliegue de versión - Team B[](13_Git%20Revert%20commit.md)

Una vez el equipo A haya realizado las acciones previas, el equipo B puede seguir el flujo normal de despliegue enviando así sus cambios a la rama develop para postermiormente pasar a release y el despliegue en producción.

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/good-practices/git-revert-commit/teamb.png)
