# Documento: historia de usuario - baja de sitio.pdf

## Página 1

1. Historias de Usuario 
Sites Inventory / Baja de Sitio  
HU-PO-001 — Baja de sitio. 
Sistema 
Sites Inventory 
Módulo (sugerido) 
Baja de sitios 
Ruta / Endpoint 
https://siteinventory.plandeobras.com/removal-
site/ 
Tipo de flujo 
Baja de sitios 
 
Declaración de la Historia 
Como 
INTEGRATEL 
Quiero 
Gestionar una baja de sitio con las casuísticas: con 
reubicación. 
Para 
Detener operaciones de servicios de antenas en 
ese punto permanentemente y mudar de sitio el 
servicio. 
Contexto 
Proceso: El proceso de esta función es generar una baja de sitio el cual será atendido por el gestor de 
desmontaje, luego tendrá que ser evaluado por el comité de revisión y si es aprobado en modulo 
Búsqueda y saneamiento se genera el requerimiento de alta. Cuando termina el proceso de 
habilitación del nuevo sitio, el flujo termina con el sitio reubicado. 
Paso dentro del proceso: Se encuentra en un proceso aislado en el modulo de baja de sitios. 
Prioridad 
Media 
Complejidad estimada 
Media 
Detalle de la necesidad 
Como gestor de desmontaje, quiero generar un requerimiento de baja de sitio (reubicación) para que sea 
analizado y aprobado por los comités a cargo.  
 
Solución funcional 
Al tener la pantalla de requerimiento de solicitud baja de sitio (reubicación), tenemos la información general para 
ser completada por el gestor: 
- Combo box editable para código único (digitar) 


---

## Página 2

- Switch para estado global (activo/inactivo) y operatividad global (operativo/inoperativo) 
- Nombre estación automatico (textarea) 
- Toggle switch para reubicación (si/no)  
- Sustento de reubicación obligatorio (file input) pdf, doc, docx, xls, xlsx 10 mb max.  
- Comentario (textarea) 
- Botón de guardar (button type submit) 
Reglas de negocio / Validaciones 
Para requerir una baja de sitio de reubicación, este debe estar en estado global activo. 
Escenarios 
[Enumerar el escenario principal y los escenarios alternos relevantes] 
Criterios de Aceptación (Gherkin) 
Dado que INTEGRATEL confirmó la reubicación del sitio para otra dirección, el gestor solicitante 
deberá llenar y completar los campos de solicitud debidamente: código único, switch de reubicación, 
cargar sustento de reubicación y clic a guardar. 
[Agregar criterios de aceptación adicionales: validaciones de campos obligatorios, mensajes de error, reglas 
específicas de negocio] 
Dado a que no se cumple algún parámetro, deberá salir una alerta de algún dato faltante o que no 
cumpla con lo establecido cuando se quiera dar clic en guardar. 
Escenarios Negativos / Manejo de Errores 
[Definir mensajes y comportamiento ante: falta de conexión, error de servicio/API, falta de permisos, datos inválidos, 
timeout] 
Definición de Listo (DoR) 
• 
[Mockup / diseño validado] 
• 
[Reglas de negocio confirmadas con el equipo funcional] 
• 
[Dependencias de integración identificadas] 
Definición de Terminado (DoD) 
• 
[Desarrollo completo y code review aprobado] 
• 
[Criterios de aceptación validados en QA] 
• 
[Validado por el usuario/negocio] 
Referencias 
Ruta / Endpoint: https://www.plandeobras.com/obra2.0/preAprob 
Mockup / Prototipo: [Adjuntar enlace a Figma u otro repositorio de diseño] 
 


---
