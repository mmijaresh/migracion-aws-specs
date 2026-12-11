---
title: "Lineamiento para el Registro de Solicitudes de Soporte de Arquitectura Digital"
module: "CoE Devops"
source_html: "A39.html"
---

## Menú de Navegación


### Vista General
- [¿Que es el CoE DevOps?](02_CoE%20Devops.md)
- [Roadmap](03_Roadmap.md)

---

# Lineamiento para el Registro de Solicitudes de Soporte de Arquitectura Digital[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

## 1. Objetivo[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Establecer las pautas para el correcto registro de solicitudes de soporte a través del Portal de Gestión de Requerimientos TI, garantizando que la información proporcionada sea clara, completa y suficiente para su atención.

---

## 2. Alcance[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Aplica a todos los colaboradores y equipos que requieran soporte funcional, técnico o asistencia relacionada con aplicaciones, plataformas, servicios o componentes tecnológicos gestionados por el área de Arquitectura Digital.

---

## 3. Consideraciones Generales[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Antes de registrar una solicitud, tenga en cuenta las siguientes recomendaciones:

- Ingresar al siguiente enlace : [Requerimiento de TI - Arquitectura Digital](https://integratelperu.atlassian.net/servicedesk/customer/portal/1156/group/1699)

![Imagen referencial](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/ticket-requirements/Solicitud-soporte-ad.png)

- En caso no le salga la opción de **Arquitectura Digital**, comunicase con el equipo de Gobierno de TI.

![Imagen referencial](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/ticket-requirements/Solicitud-soporte-opciones.png)

- Seleccionar la categoría **"Solicitud de Soporte"** cuando se requiera asistencia técnica o funcional.
- Completar todos los campos obligatorios marcados con (*).
- Proporcionar información clara, precisa y verificable.
- Adjuntar o referenciar evidencias que faciliten el análisis.
- Evitar descripciones generales o ambiguas como:

  - "No funciona".
  - "Tengo un problema".
  - "Revisar aplicación".
  - "Apóyame con este tema".

---

## 4. Instrucciones de Registro por cada campo del Formulario[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

### 4.1 Generar esta solicitud en nombre de[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Identifica al usuario o equipo para el cual se registra la solicitud.

**Consideraciones:**

- Validar que el usuario corresponda al solicitante real.
- Registrar la solicitud a nombre del equipo afectado cuando aplique.
- Verificar que la información sea coherente con el alcance solicitado.

---

### 4.2 Responsable del Seguimiento (*)[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Colaborador encargado de coordinar y dar seguimiento a la atención del ticket por parte del equipo responsable de la aplicación

**Consideraciones:**

- Seleccionar una persona con conocimiento del requerimiento.
- Asegurar que esté disponible para atender consultas durante el análisis y ejecución.
- Evitar registrar usuarios que no participarán en la coordinación de la atención.

---

### 4.3 Entorno (*)[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Ambiente donde ocurre el incidente o donde se requiere ejecutar la actividad.

**Ejemplos:**

- Desarrollo
- Certificación
- Producción

**Consideraciones:**

- Seleccionar el entorno correcto.
- Validar previamente dónde se presenta el problema.
- Una selección incorrecta puede generar retrasos en la atención.

---

### 4.4 Aplicación Afectada (*)[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Aplicación involucrada en la solicitud.

**Consideraciones:**

- Seleccionar la aplicación afectada.
- Agregar todas las aplicaciones involucradas cuando el incidente impacte más de una.
- Verificar que la selección corresponda al sistema donde se presenta el inconveniente.
- Para solicitudes de despliegue o soporte programado, seleccionar la aplicación principal sobre la cual se realizará la intervención.

---

### 4.5 Dominio de la Aplicación Afectada (*)[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Dominio funcional o tecnológico al que pertenece la aplicación.

**Consideraciones:**

- Seleccionar el dominio correcto.
- Validar la relación entre la aplicación seleccionada y el dominio.
- En caso de duda, consultar el catálogo de aplicaciones o coordinar con el equipo de Gobierno de TI.

---

### 4.6 CTI o INC Asociado[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Número de ticket relacionado con la solicitud.

**Consideraciones:**

- Registrar el identificador cuando exista una relación con:

  - Incidentes (INC)
  - Cambios (CTI)
  - Requerimientos

- **Para entorno de Producción, este campo es obligatorio**.
- Utilizar la nomenclatura oficial de la herramienta.
- Si el soporte involucra varios tickets relacionados, estos deben registrarse separados por comas (,).

**Ejemplos:**

- CTI-1111
- INC-100
- REQ-2500
- CTI-1111, INC-100, REQ-2500

---

### 4.7 Fecha de Pase a Producción (PaP)[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Fecha aprobada para la implementación o intervención en Producción.

**Consideraciones:**

- Completar únicamente cuando la solicitud esté relacionada con el entorno de Producción, **este campo es obligatorio**.
- La fecha debe coincidir con la autorización aprobada por el CAB.
- En caso de incidencia, registrar la fecha en que se detectó el problema.

---

### 4.8 Enlace de Referencia[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Dirección URL que contiene información complementaria para la atención.

**Puede incluir:**

- Enlace de Jenkins, Bitbucket, SonarQube
- Ticket relacionado.
- Aprobación de CAB.
- Documentación técnica.
- Manuales o procedimientos.
- Evidencias o reportes de pruebas.

**Consideraciones:**

- **Se recomienda completar este campo para agilizar el análisis y atención de la solicitud.**.
- Compartir enlaces vigentes y accesibles para el equipo de soporte.
- Validar los permisos de acceso antes de registrar la solicitud.

---

### 4.9 Detalle de la Solicitud (*)[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Descripción:** Campo principal para describir el requerimiento o incidente.

**La descripción debe incluir como mínimo:**

#### a) Situación Actual[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Explicar claramente qué ocurre.

**Ejemplo:**

Al intentar acceder al módulo de consultas de clientes en Producción, la aplicación presenta un mensaje de error y no permite visualizar información.

#### b) Impacto[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Indicar usuarios, áreas o procesos afectados.

**Ejemplo:**

El incidente afecta a los analistas de operaciones que utilizan diariamente el módulo para la atención de clientes.

#### c) Fecha y Hora de Ocurrencia[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Indicar cuándo inició el problema.

**Ejemplo:**

El inconveniente se presenta desde el 15/02/2025 a las 09:30 horas.

#### d) Resultado Esperado[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Indicar qué solución se espera obtener.

**Ejemplo:**

Se requiere restablecer el acceso al módulo para que los usuarios puedan realizar las consultas con normalidad.

---

## 5. Ejemplo de Registro Correcto[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

**Responsable del Seguimiento:** Fabio Colan

**Entorno:** Producción

**Aplicación Afectada:** Genesys

**Dominio de la aplicación afectada:** Arquitectura Empresarial

**CTI o INC Asociado:** CTI-23015

**Fecha de Pase a Producción (PaP):** 15/09/2026

**Enlace de Referencia:**  [https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job](https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job)

**Detalle de la Solicitud:**

Se solicita el acompañamiento y soporte del equipo de Arquitectura Digital durante la ventana de despliegue del **15/09/2026** para la aplicación de Genesys, el pase iniciara a las **23:00 hrs hasta las 01:00 hrs**.

El pase será de 3 microservicios :

- ms-genesis-login
  - ms-genesis-consulta
  - ms-genesis-carga

La cual se desplegaran con los siguientes pipelines:

- [https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job/ms-genesis-login](https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job/ms-genesis-login)
  - [https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job/ms-genesis-consulta](https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job/ms-genesis-consulta)
  - [https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job/ms-genesis-carga](https://jenkins.genesiswebapps.net/view/Genesis/job/Genesis_prod/job/Backend/job/ms-genesis-carga)

## 

![Imagen referencial](https://backstage.genesiswebapps.net/api/techdocs/static/docs/default/component/coe-devops/assets/ticket-requirements/Solicitud-soporte-formulario.png)

[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

### Información mínima requerida[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

Dependiendo del tipo de solicitud, incluir:

- Objetivo de la actividad.
- Aplicación o componente involucrado.
- Entorno afectado.
- Fecha y horario de ejecución.
- Impacto esperado.
- Ticket de cambio o incidente relacionado.
- Evidencias o enlaces de referencia.
- Persona de contacto durante la ejecución.

## 6. Criterios de Observación o Rechazo[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

La solicitud podrá ser observada cuando:

- No se complete alguno de los campos obligatorios.
- No se identifique claramente la aplicación afectada.
- No se indique el entorno correspondiente.
- No exista un responsable de seguimiento.
- La descripción no permita comprender el problema o requerimiento.
- Falten evidencias necesarias para el análisis.
- No se registre el CTI o INC cuando el entorno es Producción.
- Exista información inconsistente o contradictoria.

---

## 7. Beneficios de un Registro Correcto[](A39_Lineamiento%20para%20el%20Registro%20de%20Solicitudes%20de%20Soporte%20de%20Arquitectura%20Digital.md)

- Reducción de tiempos de atención.
- Menor cantidad de observaciones y reprocesos.
- Mejor trazabilidad de las solicitudes.
- Diagnósticos más rápidos y precisos.
- Cumplimiento eficiente de los acuerdos de nivel de servicio (SLA).
- Mayor satisfacción de los usuarios y áreas solicitantes.
