# Reglas de Negocio: Dominio Más Despliegue (RN-MAS)

> **Prefijo Oficial de Reglas:** `RN-MAS-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-MAS-XXX`  
> **Flujo de Referencia:** `02_contexto/flujos/mas_despliegue/obras_despliegue.md` (`FLUJO-MAS-DESPLIEGUE`)  
> **Fuente:** Manual Operativo del Proceso de Gestión de Obras +Despliegue v1.0

---

## Catálogo Oficial de Reglas de Negocio

### `RN-MAS-001`: Validación de Campos Mandatorios para Registro de Obra
* **Descripción:** Para crear un nuevo Itemplan en el módulo `Registro Obra Pin`, el formulario exige obligatoriamente los siguientes 9 campos: `Proyecto`, `Subproyecto`, `Fase` (fase activa actual), `Contrato Padre`, `Proveedor` (EECC asignada), `Contrato Marco`, `Código Sitio` (debe existir en Site Inventory), `Descripción de Obra` y `Fecha Prev. Ejecución`.
* **Tipo:** Validación / Bloqueante.
* **Comportamiento en Fallo:** El sistema no genera el código correlativo de Itemplan y resalta los campos faltantes o inválidos.
* **Mensaje Asociado:** `MSG-MAS-001`.

### `RN-MAS-002`: Retorno por Rechazo de Cotización a la EECC
* **Descripción:** Si el gestor de Integratel rechaza la cotización económica presentada por la EECC desde el módulo `Consulta +Despliegue`, el Itemplan debe retornar automáticamente del estado `EN APROBACIÓN` al estado `REGISTRADO`, habilitando a la contratista para ajustar partidas y montos.
* **Tipo:** Transición de Estado / Flujo.
* **Comportamiento:** Se notifica a la EECC con las observaciones del rechazo para su recotización.
* **Mensaje Asociado:** `MSG-MAS-002`.

### `RN-MAS-003`: Datos Mandatorios para Atención de Creación de OC por GETEC
* **Descripción:** Para atender la solicitud de creación de OC generada por HubLean (`PDT. OC`), el archivo de carga masiva procesado por GETEC debe contener estrictamente los cuatro atributos de sincronización con SAP: `Cód. Solicitud` (formato YYYY-MM-XXXXX), `Cesta`, `Orden de Compra` y `Monto SAP`.
* **Tipo:** Integración / Consistencia de Datos.
* **Comportamiento:** La solicitud de creación cambia a `ATENDIDO` y el Itemplan pasa al estado `EN OBRA`.
* **Mensaje Asociado:** `MSG-MAS-003`.

### `RN-MAS-004`: Requisitos Integrales de Liquidación de Obra
* **Descripción:** La liquidación de una obra por la EECC requiere el cumplimiento conjunto de dos condiciones:
  1. Liquidación de POs de mano de obra con cantidades y partidas ejecutadas.
  2. Carga obligatoria de archivos de evidencia técnica y fotográfica en los formatos permitidos (`.pdf, .doc, .xlsx, .zip, .ppt`).
* **Tipo:** Validación Técnica y Documental.
* **Comportamiento:** Al cumplir ambos requisitos, el Itemplan transiciona del estado `EN OBRA` al estado `PRE-LIQUIDADO`.
* **Mensaje Asociado:** `MSG-MAS-004`.

### `RN-MAS-005`: Retorno por Rechazo de Liquidación a Estado EN OBRA
* **Descripción:** Si el gestor de Integratel rechaza la liquidación o las evidencias desde la `Bandeja Validación`, el Itemplan debe retornar del estado `PRE-LIQUIDADO` al estado `EN OBRA`, bloqueando la generación de solicitudes de edición/certificación hasta que la EECC re-liquide y subsane las observaciones.
* **Tipo:** Transición de Estado / Calidad de Obra.
* **Comportamiento:** La obra vuelve a estar disponible en `Consulta +Despliegue` para ajuste de la EECC.
* **Mensaje Asociado:** `MSG-MAS-005`.

### `RN-MAS-006`: Disparo Condicional de Solicitud de Edición de OC
* **Descripción:** Al validar la obra (`Terminar obra` en estado `TERMINADO`), HubLean debe comparar automáticamente el monto de la creación inicial de OC contra el monto total liquidado:
  - Si `Monto Liquidado != Monto Creación OC`: Se genera automáticamente una solicitud de tipo `EDICIÓN OC` en estado `PENDIENTE`.
  - Si `Monto Liquidado == Monto Creación OC`: No se genera solicitud de edición y el flujo continúa directamente con la certificación.
* **Tipo:** Regla Financiera / Disparo Asíncrono.
* **Mensaje Asociado:** `MSG-MAS-006`.

### `RN-MAS-007`: Secuencia Jerárquica Estricta de Firmas Digitales
* **Descripción:** En la `Bandeja de Firmas Digitales`, la suscripción del Acta de Certificación debe respetar estrictamente el orden secuencial de roles configurados en el subproyecto:
  $$\text{Paso 1: Jefe EECC} \longrightarrow \text{Paso 2: Supervisor} \longrightarrow \text{Paso 3: Jefe TDP} \longrightarrow \text{Paso 4: Gerente TDP}$$
  Ningún firmante superior puede suscribir el acta si el firmante del nivel previo no ha emitido su firma digital aprobatoria.
* **Tipo:** Autorización Jerárquica / Bloqueante.
* **Mensaje Asociado:** `MSG-MAS-007`.

### `RN-MAS-008`: Sincronización Obligatoria entre Edición de OC y Firmas para Certificar
* **Descripción:** La solicitud de certificación generada (`CERTIFICACIÓN OC`) no puede pasar al estado `PENDIENTE` ni permitir que el Itemplan cambie a `EN CERTIFICACIÓN` hasta que se cumplan simultáneamente dos condiciones:
  1. El 100% de los firmantes digitales hayan suscrito el acta de certificación.
  2. La solicitud de `EDICIÓN OC` (si fue generada por `RN-MAS-006`) haya sido atendida y cerrada en SAP por GETEC.
  Si las firmas concluyen antes de la edición, la certificación permanece en estado intermedio `PENDIENTE DE EDICIÓN`.
* **Tipo:** Orquestación / Sincronización de Procesos.
* **Mensaje Asociado:** `MSG-MAS-008`.
