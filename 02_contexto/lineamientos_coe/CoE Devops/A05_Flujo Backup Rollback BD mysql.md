---
title: "Flujo Backup Rollback BD mysql"
module: "CoE Devops"
source_html: "A05.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Flujo Backup Rollback BD mysql[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

Fecha: 05-09-2023 18:27

El propósito de este documento es guiar en la configuración e ejecución de pipeline para generar Backup de BD mysql y Resturación de Backup de BD mysql. Este documento está dirigido a los LT, arquitectos, desarrolladores, operaciones y demás personal técnico que necesite hacer rollback de Una BD mysql

## # CONTROL DE VERSIONES DEL DOCUMENTO[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

​
|VERSIÓN|FECHA|DESCRIPCIÓN|RESPONSABLE|
|-|-|-|-|
|1.0|07/02/2023|Versión inicial|Willy Ramos|
|2.0|13/08/2023|Actualización de la Documentación|Alexis Huarac|
​

## 1. PROPÓSITO[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

El propósito de este documento es guiar en hacer uso de los pipelines de generación de backup de BD mysql y asi mismo restaurar un backup de BD mysql

## 1.1  Requisitos previos:[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

### 1.1.1 Aprovisionar File Share:[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

Solicitar al equipo de ingenieria (dev y cert) y operaciones(prod) el aprovisionamiento de un fileShare, se le debe de proporcionar el identificador el siguiente identificador para su creación  "**backupdb**" 

**Nomenclatura:**  sc + team+ backupdb + jobEnv (ambiente)
Ejemplo: scgenesisbackupdbdev

### 1.1.2. Registrar los siguientes secretos en su respectivo ambiente de KV[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

- Host: [APPLICATION]–[DATABASE]-[HOST]
- Name: [APPLICATION]–[DATABASE]-[NAME]
- Pasword: [APPLICATION]–[DATABASE]-[PASWORD]
- Username [APPLICATION]–[DATABASE]-[USERNAME] - usuario de bd con permisos de generar y restaurar backup de BD

### 1.1.3. Solicitar creación de usuario de base de datos[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

Solicitar al responsable de la administración de la BD la generación de un usuario de tipo admin para la generación de backup de BD y restauración de BD, no se debe de usar el usuario sysadmin.

Luego de tener el usuario de Base de datos, proceder en actualizar el usuario correspondiente como se indica en el punto 1.1.2

## 2.1. PIPELINES IMPLICADOS:[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

### 2.1.1. Pipeline de generación de Backup[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

En el campo versión, ingresar una versión para el backup a generar, durante la ejecución del pipeline
 se realizará una tarea de asignar a la aplicación de magento en modo de mantenimiento, luego procederá con la
 generación de backup
 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/flow-bk-rollback-mysql/generateBackup.png)

### 2.1.2. Pipeline de Rollback de BD[](A05_Flujo%20Backup%20Rollback%20BD%20mysql.md)

En el campo versión, ingresar la versión de backup generado en el paso anterior
 

![](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/guideline/pipelines-ci-cd/magento/flow-bk-rollback-mysql/restoreBackup.png)
