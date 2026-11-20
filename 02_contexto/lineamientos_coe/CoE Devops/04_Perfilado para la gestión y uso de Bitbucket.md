---
title: "Perfilado para la gestión y uso de Bitbucket"
module: "CoE Devops"
source_html: "04.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Perfilado para la gestión y uso de Bitbucket[](04_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Bitbucket.md)

## Introducción[](04_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Bitbucket.md)

La siguiente página tiene como objetivo detallar el proceso de perfilado en Bitbucket, una plataforma de control de versiones basada en Git que permite la gestión eficiente del código fuente, la colaboración entre equipos de desarrollo y la automatización de flujos de trabajo.
El perfilado en Bitbucket consiste en la configuración y definición de roles, permisos y buenas prácticas que aseguren una administración segura, ordenada y alineada con los objetivos del equipo o la organización. 

## Tipo de permisos en Bitbucket[](04_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Bitbucket.md)

| **Permiso\Detalle** | **Browse** | **Clone/Pull/Fork** | **Create, browse, comment on pull request** | **Push** | **Create repository** | **Create Project** | **Edit settings** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Admin** | X | X | X | X | X | X | X |
| **Create** | X | X | X | X | X | X | - |
| **Write** | X | X | X | X | - | - | - |
| **Read** | X | X | - | - | - | - | - |

## 1. PERFILADO SOBRE REPOSITORIOS DE APLICACIONES[](04_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Bitbucket.md)

Asignación de los permisos de acuerdo con el rol:

| **Grupo Bitbucket** | **Tipo Permiso** | **Descripcipon** | **Rol** |
| --- | --- | --- | --- |
| **XXXX_LT** | Write | Grupo orientado para el perfil LT y cuente con permisos de escritura sobre los repositorios del proyecto. | **Líder Técnico** |
| **XXXX_DEVELOP** | Write | Grupo orientado para el perfil Developer y cuente con permisos de escritura sobre los repositorios del proyecto. | **Desarrollador** |
| **XXXX_ARCHITECT** | Read | Grupo orientado para el perfil Arquitecto de TdP y cuente con permisos para ver los repositorios del proyecto | **Arquitecto** |
| **CERTIFICADOR_QA** | Read | Grupo orientado a los operadores de entornos de pases en certificación. | **Gestor de ambientes de certificación** |
| **REVIEWER_OPERATOR** | Write | Grupo orientado para el perfil del equipo de Cambios y cuente con permisos de escritura sobre los repositorios del proyecto para cumplir con su rol de revisor de cambios a la rama main y/o master. | **- Equipo CAB**  **- Equipo CAB Plataforma** |
| **OPERADOR_PROD_DEVOPS** | Write | Grupo orientado a los operadores de pases en producción con permisos solo sobre los proyectos CFG de producción. | **- Gestor de Operaciones**  **- Gestor de Plataforma** |

*Donde XXXX es el nombre del aplicativo o team.*

Adicionalmente, se tiene una restricción de las ramas de los repositorios de acuerdo con el grupo de Bitbucket:

| **Branch\Detalle** | **Write** | **Delete** | **Rewrite History** | **Aprobar PR** | **Merge PR** | **Default reviewer** |
| --- | --- | --- | --- | --- | --- | --- |
| main  master | - | No permitido | Permitido | - | - | REVIEWER_OPERATOR |
| release | - | No permitido | Permitido | - | - | No aplica |
| hotfix | - | No permitido | Permitido | - | - | No aplica |
| develop | XXXX_LT | Permitido | Permitido | XXXX_LT | XXXX_LT | No aplica |
| feature | XXXX_LT  XXXX_DEVELOP | Permitido | Permitido | XXXX_LT  XXXX_DEVELOP | XXXX_LT  XXXX_DEVELOP | No aplica |

## 2. PERFILADO SOBRE REPOSITORIOS DE TIPO CFG[](04_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Bitbucket.md)

| **Ambiente** | **Tipo Permiso** | **Rol** |
| --- | --- | --- |
| desarrollo | Write | XXXX_DEVELOP  XXXX_LT |
| certificación | Write | XXXX_LT  CERTIFICADOR_QA |
| producción | Write | OPERADOR_PROD_DEVOPS  XXXX_LT (Nota) |

*Nota: Los Líderes Técnicos tienen permisos acotados sobre el CFG-PROD en ramas del tipo feature (no aplica master ni main)*

## 3. PERFILADO SOBRE REPOSITORIOS DE TESTING[](04_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Bitbucket.md)

Asignación de los permisos de acuerdo con el rol:

| **Grupo Bitbucket** | **Tipo Permiso** | **Descripcipon** | **Rol** |
| --- | --- | --- | --- |
| **CERTIFICADOR_QA** | Write | Grupo orientado a los QA que realizan pruebas automatizadas en los entornos de desarrollo y certificación. | **QA** |
| **CERTIFICADOR_QAN** | Write | Grupo orientado a los QAN que realizan pruebas automatizadas en los entornos de producción. | **QAN** |
| **REVIEWER_QAN** | Read | Grupo orientado a los QAN que realizan validaciones sobre los scripts de automatización. | **Líder QAN** |

Adicionalmente, se tiene una restricción de las ramas de los repositorios de acuerdo con el grupo de Bitbucket:

| **Branch\Detalle** | **Write** | **Delete** | **Rewrite History** | **Aprobar PR** | **Merge PR** | **Default reviewer** |
| --- | --- | --- | --- | --- | --- | --- |
| main  master | REVIEWER_QAN | No permitido | Permitido | REVIEWER_QAN | REVIEWER_QAN | No aplica |
| qandev | REVIEWER_QAN  CERTIFICADOR_QAN | No permitido | Permitido | REVIEWER_QAN  CERTIFICADOR_QAN | REVIEWER_QAN  CERTIFICADOR_QAN | No aplica |
| release/certification | CERTIFICADOR_QAN  CERTIFICADOR_QA | No permitido | Permitido | REVIEWER_QAN  CERTIFICADOR_QAN | REVIEWER_QAN  CERTIFICADOR_QAN | No aplica |
| develop | CERTIFICADOR_QAN  CERTIFICADOR_QA | Permitido | Permitido | REVIEWER_QAN  CERTIFICADOR_QAN | REVIEWER_QAN  CERTIFICADOR_QAN | No aplica |
| scriptdevelop | CERTIFICADOR_QAN  CERTIFICADOR_QA | Permitido | Permitido | REVIEWER_QAN  CERTIFICADOR_QAN | REVIEWER_QAN  CERTIFICADOR_QAN | No aplica |
| feature | CERTIFICADOR_QAN  CERTIFICADOR_QA | Permitido | Permitido | REVIEWER_QAN  CERTIFICADOR_QAN | REVIEWER_QAN  CERTIFICADOR_QAN | No aplica |
