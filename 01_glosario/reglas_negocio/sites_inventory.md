# Reglas de Negocio: Dominio Sites Inventory (RN-SIT)

> **Prefijo Oficial de Reglas:** `RN-SIT-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-SIT-XXX` / `MSG-ERR-XXX`  
> **Flujos Oficiales de Referencia:**  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_sin_reubicacion.md) (`FLUJO-SIT-BAJA-NR`)  
> - [`02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md`](../../02_contexto/flujos/sites_inventory/baja_sitio_con_reubicacion.md) (`FLUJO-SIT-BAJA-R`)  
> - [`02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md`](../../02_contexto/flujos/sites_inventory/busqueda_y_saneamiento.md) (`FLUJO-SIT-BYS`)

---

## 1. Reglas Generales y Filtros de Entrada (Bajas de Sitio)

### `RN-SIT-001`: Estados Permitidos para Solicitar Baja de Sitio
* **Descripción:** Solo los sitios cuyo estado actual sea `ACTIVO` o `SUSPENDIDO` pueden ser objeto de solicitud de baja. Sitios en estado `INACTIVO`, `DADO_DE_BAJA` o `EN_MIGRACION` bloquean inmediatamente el flujo.
* **Tipo:** Bloqueante funcional (UI y Backend).
* **Mensaje:** `MSG-ERR-010`.

### `RN-SIT-002`: Validación de Titularidad del Servicio
* **Descripción:** El operador titular del servicio debe ser estrictamente `TDP`. Si pertenece a un operador tercero sin convenio activo, la solicitud de baja queda bloqueada.
* **Tipo:** Bloqueante funcional.
* **Mensaje:** `MSG-ERR-011`.

### `RN-SIT-003`: Sustento Técnico Obligatorio
* **Descripción:** Toda solicitud de baja (tanto NR como R) exige la carga obligatoria de un archivo de sustento técnico en formatos admitidos (`.pdf, .doc, .docx, .xls, .xlsx`) de tamaño no mayor a **10 MB**.
* **Tipo:** Validación documental.
* **Mensaje:** `MSG-ERR-012`.

### `RN-SIT-004`: Inoperatividad Automática por Reubicación
* **Descripción:** Al activar el switch o casuística de reubicación, la operatividad global del sitio cambia automáticamente a `INOPERATIVO` en la pantalla y en el registro resultante.
* **Tipo:** Transición UI / Consistencia Operativa.
* **Mensaje:** `MSG-SIT-010`.

### `RN-SIT-005`: Permisos de Acceso, Segregación y Confidencialidad por Empresa
* **Descripción:** El usuario debe contar con rol activo y permisos de lectura sobre el inventario (`Sites Inventory`). Los contratistas y usuarios externos solo pueden consultar sitios correspondientes a su empresa titular o contrata asignada.
* **Tipo:** Seguridad / Control de Acceso RBAC.
* **Mensaje:** `MSG-ERR-001`.

### `RN-SIT-006`: Delimitación Estricta de Alcance Transaccional
* **Descripción:** El flujo de creación de solicitudes de baja finaliza formalmente en la confirmación del modal y persistencia en base de datos. La gestión de servicios de terceros queda expresamente fuera de alcance del formulario.
* **Tipo:** Alcance Funcional / Delimitación.
* **Mensaje:** `MSG-CNF-010`.

### `RN-SIT-007`: Cierre y Transición de Estados de Requerimiento
* **Descripción:** Las solicitudes registradas inician en estado `PENDIENTE_COMITE` o `PENDIENTE_EVALUACION` y solo transicionan tras el veredicto colegiado correspondiente.
* **Tipo:** Máquina de Estados / Transición.
* **Mensaje:** `MSG-SUC-010`.

### `RN-SIT-008`: Notificación Asíncrona y Publicación de Eventos CloudEvents
* **Descripción:** Toda creación o cambio de estado en solicitudes de baja de sitio debe publicar un evento de dominio CloudEvents v1.0 en el tópico Kafka de Sitios para sincronización con los sistemas periféricos.
* **Tipo:** Integración / FastData.
* **Mensaje:** `MSG-SUC-010`.

### `RN-SIT-009`: Validación de Existencia de Código Único en Consulta
* **Descripción:** Si el parámetro de Código Único ingresado o recibido en la URL no existe en el inventario activo o se encuentra dado de baja definitiva sin ficha disponible, el sistema debe bloquear la carga y emitir la alerta correspondiente.
* **Tipo:** Bloqueante de Consulta / Integridad.
* **Mensaje:** `MSG-SIT-ERR-004`.

---

## 2. Reglas del Flujo de Desmontaje (Baja sin Reubicación - NR)

### `RN-SIT-010`: Bifurcación Estricta de Flujos NR vs R
* **Descripción:** El interruptor `¿Es una reubicación?` bifurca irreversiblemente el ciclo de vida:
  - **Switch Desactivado (NR):** Conduce al flujo de Desmontaje puro (`FLUJO-SIT-BAJA-NR`), derivando al Comité Evaluador y al Gestor de Desmontaje. No genera Requerimiento de Alta.
  - **Switch Activado (R):** Conduce al flujo de Reubicación (`FLUJO-SIT-BAJA-R`), derivando al Gestor Reubicador y generando un Requerimiento de Alta en B&S.
* **Tipo:** Enrutamiento / Flujo.

### `RN-SIT-011`: Unanimidad Mandatoria del Comité Evaluador en Baja NR
* **Descripción:** Para que una solicitud de baja NR avance de la etapa `Solicitud de Baja` a `Gestión de Requerimiento de Baja` (`PENDIENTE`), el 100% de las áreas designadas en el Comité Evaluador deben haber emitido veredicto `Aprobar`.
  - Si al menos un integrante emite `Observar`: La solicitud pasa a `OBSERVADO`.
  - Si al menos un integrante emite `Desaprobar`: La solicitud pasa a `DESAPROBADO` y el proceso termina sin desmontaje.
* **Tipo:** Autorización Unánime / Bloqueante.
* **Mensaje:** `MSG-SIT-014`.

### `RN-SIT-012`: Cierre e Inactivación Automática de Sitio tras Desmontaje
* **Descripción:** Al momento en que el Gestor de Desmontaje atiende el requerimiento registrando la `Fecha de Baja de Sitio` y validando el cierre (`FINALIZADO`), HubLean actualiza automáticamente los atributos maestros del Código Único en el inventario:
  - `Estado Global` $\longrightarrow$ `INACTIVO`.
  - `Operatividad Global` $\longrightarrow$ `INOPERATIVO`.
  - `Fecha de Baja de Sitio` $\longrightarrow$ Fecha efectiva registrada.
* **Tipo:** Transición de Estado Automática / Consistencia.

### `RN-SIT-013`: Nomenclaturas Oficiales de Requerimientos de Baja
* **Descripción:** El sistema debe generar identificadores correlativos automáticos según la casuística:
  - Baja Sin Reubicación: `BAJA-NR-AAAAMM-######` (ej: `BAJA-NR-202608-000045`).
  - Baja Con Reubicación: `BAJA-R-AAAAMM-######` (ej: `BAJA-R-202608-000012`).
* **Tipo:** Nomenclatura / Integridad.

---

## 3. Reglas del Flujo de Reubicación (Baja con Reubicación - R)

### `RN-SIT-014`: Generación de Código Único Reubicado con Sufijo `_REEM`
* **Descripción:** El nuevo candidato generado en B&S a partir de una Baja R mantiene el nombre de estación original agregando obligatoriamente el sufijo `_REEM` (ej: `SM00681 — REP_SAN_FERNANDO_REEM`), vinculando además en sus metadatos el `Código Único (Anterior)` para auditoría y trazabilidad histórica.
* **Tipo:** Nomenclatura / Trazabilidad.

### `RN-SIT-015`: Cierre Automático de Baja R tras la Puesta en Servicio (`P.E.S.`)
* **Descripción:** La solicitud de baja `BAJA-R-…` permanece en seguimiento hasta que el Requerimiento de Alta en B&S alcanza el estado `Finalizado Implementación`. Al registrar el Gestor TDP la Fecha `P.E.S.`, el sistema cierra de forma desatendida y automática la solicitud de Baja R a estado `FINALIZADO`.
* **Tipo:** Sincronización Asíncrona entre Procesos.

---

## 4. Reglas del Proceso de Búsqueda y Saneamiento (B&S)

### `RN-SIT-016`: Estructura del Código de Seguimiento
* **Descripción:** Todo candidato asignado a un Torrero genera un Código de Seguimiento con la siguiente taxonomía:
  $$\text{[Prefijo]}-\text{[TipoAdquisición]}-\text{[Año\&Mes]}-\text{[ID]}-\text{[Candidato]}$$
  - **Prefijos:** `CSA` para Plan Móvil (Obras / Regulatorio); `CSR` para Plan de Reubicaciones.
  - **Tipo de Adquisición:** `TOR-COLO` (Coubicación en torre existente); `TOR-NUEVO` (BTS / Construcción nueva).
  - **Candidato:** Dígito numérico correlativo (`1`, `2`, `3`...).
* **Tipo:** Nomenclatura / Jerarquía de Candidatos.

### `RN-SIT-017`: Parámetros de Altura según Clasificación de Torre
* **Descripción:** En la etapa de Gestión de Búsqueda:
  - Si `Clasificación de Torre = Greenfield` (Terreno natural): Es obligatorio registrar `Altura de Torre`, y el sistema fija y bloquea `Altura de Edificio = 0`.
  - Si `Clasificación de Torre = Rooftop` (Azotea / Edificación): Es obligatorio registrar tanto `Altura de Torre` como `Altura de Edificio` ($> 0$).
* **Tipo:** Validación Física / Consistencia Técnica.

### `RN-SIT-018`: Asignación Automática de Plazos Contractuales
* **Descripción:** En Gestión Administrativa, el plazo contractual se calcula automáticamente a partir del Tipo de Adquisición:
  - `TOR-COLO` (Coubicación) $\longrightarrow$ Plazo predeterminado de **5 años**.
  - `TOR-NUEVO` (BTS) $\longrightarrow$ Plazo predeterminado de **10 años**.
* **Tipo:** Regla Contractual / Negocio.

### `RN-SIT-019`: Restricción de Renta en Vía Pública
* **Descripción:** Si en Gestión Administrativa se marca la casilla `Instalación en Vía Pública`, el sistema bloquea y fuerza:
  - `Indicativo de Renta de Piso` $\longrightarrow$ `Sin renta`.
  - `Tipo de Adquisición de Piso` $\longrightarrow$ `Tercero`.
* **Tipo:** Validación Contractual.

### `RN-SIT-020`: Condicional de Instalación de Equipos por Torrero
* **Descripción:** 
  - Si `Instalación Equipos por Torrero = SÍ`: En Gestión de Implementación es obligatorio ingresar la `Fecha de Inicio de Instalación` y el `Gestor de Implementación`.
  - Si `Instalación Equipos por Torrero = NO`: Es obligatorio vincular el código de `Item Plan` de Fija/Despliegue y el `Gestor de Implementación`.
* **Tipo:** Integración Cross-Domain (`Sites` $\leftrightarrow$ `Fija/Despliegue`).

### `RN-SIT-021`: Validación Obligatoria e Independiente de Energía AC y DC
* **Descripción:** Los reportes técnicos de Energía AC y Energía DC se evalúan de forma independiente por el área de Energía. No se permite cargar el Acta de Aceptación ni la Carta de Inicio en Gestión de Implementación hasta que **ambos suministros (AC y DC)** cuenten con el estado aprobado (`Validado`).
* **Tipo:** Compuerta de Calidad / Bloqueante.

### `RN-SIT-022`: Bloqueo de Gestión de Rentas Contractuales
* **Descripción:** El área de Contratos / Legal tiene estrictamente bloqueada la liquidación o gestión de pagos de renta a propietarios y torreros para sitios que no hayan alcanzado formalmente el estado `Finalizado Implementación`.
* **Tipo:** Control Financiero / Auditoría.

### `RN-SIT-023`: Taxonomía y Derivación a Estados de Truncado
* **Descripción:** Cuando un gestor o validador dictamina la inviabilidad de un candidato, el estado se clasifica automáticamente según la fase activa:
  - Rechazo en Fases 1 a 6 (Búsqueda, Proyecto, Administrativa, Entrega de Obra) $\longrightarrow$ `Trunco en B&S`.
  - Rechazo en Fases 7 u 8 (Energía AC/DC, Acta de Aceptación, Carta de Inicio) $\longrightarrow$ `Trunco Implementación`.
* **Tipo:** Transición de Excepción / Ciclo de Vida.

---

## 5. Reglas de Consulta y Ficha Técnica de Sitios

### `RN-SIT-024`: Navegación Reactiva y Persistencia de Contexto por Pestañas
* **Descripción:** La alternancia entre las pestañas de la ficha técnica de un sitio (Información Básica, Torre, Propietario, Actividades) debe realizarse sin recargar la página completa (SPA/Microfrontend), manteniendo en memoria el contexto del sitio consultado y preservando el estado de navegación.
* **Tipo:** Comportamiento UI / Estado Reactivo.
* **Mensaje:** `MSG-SIT-INF-004`.

### `RN-SIT-025`: Auditoría de Acceso y Consulta de Ficha Técnica
* **Descripción:** Todo acceso y visualización de la ficha técnica detallada de un sitio debe registrarse en los logs de auditoría interna de la plataforma (usuario, timestamp UTC, IP origen, código único consultado y pestañas visualizadas), asegurando trazabilidad y cumplimiento de seguridad.
* **Tipo:** Auditoría / Trazabilidad de Seguridad.
* **Mensaje:** `MSG-SIT-INF-001`.

