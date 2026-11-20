---
title: "Perfilado para la gestión y uso de Jenkins"
module: "CoE Devops"
source_html: "05.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Perfilado para la gestión y uso de Jenkins[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

## Introducción[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

La siguiente página tiene como objetivo definir y gestionar los distintos niveles de acceso y responsabilidades de los usuarios dentro de la plataforma de integración continua. 

A través del perfilado, se asignan permisos específicos que regulan qué acciones puede realizar cada usuario o grupo, como ejecutar pipelines, administrar configuraciones, visualizar resultados de builds o gestionar credenciales. Esta sección detalla los roles más comunes utilizados en Jenkins, los permisos asociados a cada uno, y las recomendaciones para su correcta aplicación según el tipo de usuario o equipo.

## Tipo de permisos en Jenkins[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

### Permisos Globales por rol[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

| **Grupo Jenkins** | **Tipo Permiso** | **Descripción** | **Rol** |
| --- | --- | --- | --- |
| **JENKINS_READ** | Global Read (Login) | Grupo con permiso global que se asigna a todos los usuarios para que puedan acceder a la herramienta. | Todos |
| **INGENIERIA** | Credentials | Grupo con permiso para que el equipo de Ingeniería pueda gestionar las credenciales en Jenkins | Ingeniería |
| **ADMIN** | Admin | Grupo con permiso de administrador en la herramienta | Equipo AD |

### Permisos Por Proyecto[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

| **Tipo Permiso** | **Pipeline** | **Credentials** |
| --- | --- | --- |
| **Read** | X | - |
| **Build** | X | - |
| **Configure** | X | - |
| **Update** | - | X |

## 1. PERFILADO SOBRE CARPETAS DE APLICACIONES[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

Asignación de los permisos de acuerdo con el rol:

| **Grupo Jenkins** | **Tipo Permiso** | **Ambiente** | **Descripcipon** | **Rol** |
| --- | --- | --- | --- | --- |
| **XXXX_DEVELOP** | Build | Desarrollo | Grupo orientado para el perfil Developer y cuente con permisos de ejecución de jobs en desarrollo. | **Desarrollador** |
| **XXXX_LT_VIEW** | Read | - Certificación  - Producción | Grupo orientado para el perfil LT y cuente con permisos de lectura de logs en certificación y producción. | **Líder Técnico** |
| **XXXX_LT_WRITE** | Build | Desarrollo | Grupo orientado para el perfil LT y cuente con permisos de ejecución de jobs en desarrollo. | **Líder Técnico** |
| **OPERADOR_PROD_DEVOPS** | Build | Producçión | Grupo orientado para el perfil Operador y cuente con permisos de ejecución de jobs en producción. | **- Gestor de Operaciones**  **- Gestor de Plataforma** |
| **CERTIFICADOR_QA** | Build | - Desarrollo (Testing)  - Certificación | Grupo orientado para el perfil QA y cuente con permisos de ejecución de jobs de pruebas en desarrollo y certificación y desplegar cambios en el ambiente de certificación. | **QA** |
| **CERTIFICADOR_QAN** | Build | Producción (Testing) | Grupo orientado para el perfil QAN y cuente con permisos de ejecución de jobs de pruebas en producción. | **QAN** |
| **REVIEWER_OPERATOR** | Read | - Certificación  - Producción | Grupo orientado para el perfil CAB y cuente con permisos de lectura de logs en certificación y producción. | **- Equipo CAB**  **- Equipo CAB Plataforma** |

*Donde XXXX es el nombre del aplicativo o team.*

## 2. PERFILADO SOBRE CARPETAS DE TESTING[](05_Perfilado%20para%20la%20gesti%C3%B3n%20y%20uso%20de%20Jenkins.md)

Asignación de los permisos de acuerdo con el rol:

| **Grupo Jenkins** | **Tipo Permiso** | **Carpeta** | **Descripcipon** | **Rol** |
| --- | --- | --- | --- | --- |
| **CERTIFICADOR_QA** | Build | Testing | Permiso para que el equipo QA pueda gestionar sus propios repositorios y utilitarios. | **QA** |
| **CERTIFICADOR_QAN** | Build | Testing | Permiso para que el equipo QA pueda gestionar sus propios repositorios y utilitarios. | **QAN** |
