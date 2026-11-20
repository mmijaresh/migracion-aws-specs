---
title: "Peer-review"
module: "CoE Seguridad"
source_html: "10.html"
---

## Menú de Navegación


### Vista General
- [¿Qué es CoE Seguridad?](02_%C2%BFQu%C3%A9%20es%20CoE%20Seguridad.md)
- [Roadmap](https://backstage.genesiswebapps.net/docs/default/component/coe-security/overview/roadmap/)

---

# Peer-review

El presente documento tiene como objetivo establecer un procedimiento para la revisión por pares, describiendo cada etapa y detallando los requerimientos básicos para llevarlo a cabo.

### **Procedimiento de Revisión por pares (Peer Review)**[](10_Peer-review.md)

## 1. Definiciones[](10_Peer-review.md)

- **Defectos:** Bugs, errores o imperfectos que pueden causar un resultado no deseado o incumplimiento de un requerimiento de software.

- **Feature:** Es una unidad funcional de un sistema de software que satisface un requisito, representa una decisión de diseño, y puede generar una opción de implementación.

- **Revisión de código:**  Evaluar cualquier código nuevo en busca de defectos y verificar que se mantienen los estándares de calidad establecidos por la organización.

- **Revisión por pares:** Tipo de revisión de código realizada por dos desarrolladores en simultáneo con el fin de encontrar defectos, proponer mejoras o buenas prácticas que puedan ser replicadas en otros proyectos.

## 2. Revisión de código[](10_Peer-review.md)

La revisión del código es un proceso de verificación del código por parte de otro desarrollador. El objetivo principal de la revisión del código es mantener una alta calidad del código. La revisión del código puede exponer problemas de lógica, legibilidad, dependencias y ayuda a mejorar la capacidad de darle mantenimiento. La revisión del código es útil en cualquier equipo y se recomienda realizarla con la ayuda de una lista de verificación. 

## 3. Listas de verificación[](10_Peer-review.md)

Una lista de verificación ayuda a crear un enfoque estructurado para las revisiones de código. Además, incluyen todos los controles de calidad que debe realizar antes de un “commit” o “merge” al código. 

### Ejemplo de lista de verificación para Java[](10_Peer-review.md)

[https://deepsource.io/blog/java-code-review-guidelines/](https://deepsource.io/blog/java-code-review-guidelines/)

## 4. Procedimiento de revisión por pares y metodología implementada[](10_Peer-review.md)

Realizar una revisión por pares requiere de seriedad y compromiso de parte del equipo que llevará a cabo esta práctica. Un factor clave para el éxito de este procedimiento es que se revisa el producto o trabajo realizado, no al autor del código o desarrollador.

### Beneficios de la revisión por pares[](10_Peer-review.md)

- Es uno de los métodos más eficientes y eficaces para identificar defectos en fases tempranas del proyecto.
- Permite compartir conocimiento entre los miembros del equipo de desarrollo.
- Ayuda a los miembros del equipo a socializar, intercambiar opiniones y a hacer trabajo en equipo. 

La metodología a utilizar ha tomado como referencia el método Fagan. Los roles identificados en este procedimiento son autor del código (desarrollador), revisor del código (desarrollador Senior) y líder del equipo. Las fases que se han definido son las siguientes:

### Planificación[](10_Peer-review.md)

El autor solicita un revisor al líder del equipo y se reúnen (forma remota o presencial). Son objetivos de esta fase:
-   Definir alcance del código bajo revisión (Pull Request).
-   Definir revisor del código.
-   Definir fecha de reunión de inspección.

### Reunión de inspección[](10_Peer-review.md)

El autor y el revisor se reúnen (forma remota o presencial) y con el apoyo de una lista de verificación, identifican los defectos y proponen mejoras. En caso no existan defectos y/o mejoras, se da por concluido el procedimiento. Es objetivo de esta fase:
-   Obtener un listado de defectos y/o mejoras.
-   Definir fecha de reunión de verificación.

### Rehacer[](10_Peer-review.md)

Los defectos y/o mejoras encontradas durante la reunión de inspección son resueltos por el autor del código. Es objetivo de esta fase:
-   Corregir los defectos obtenidos en la reunión de inspección.
-   Implementar las mejoras e identificar las buenas prácticas para poder aplicarlas en futuros proyectos.

### Verificación[](10_Peer-review.md)

El autor y el revisor deben verificar que se hayan solucionado todos los defectos y que no se hayan insertado nuevos defectos mientras se corregían los defectos iniciales. Es objetivo de esta fase:
-   Dar por concluido el procedimiento de revisión de pares y aprobar los cambios.
