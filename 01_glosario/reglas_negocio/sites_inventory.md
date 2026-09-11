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

### `RN-SIT-011`: Auditoría de Acceso y Consulta de Ficha Técnica
* **Descripción:** Todo acceso y visualización de la ficha técnica de un sitio debe quedar registrado en los logs de auditoría interna de la plataforma, capturando identificador de usuario, timestamp, dirección IP, código único consultado y secciones visitadas para fines de trazabilidad operativa y seguridad.
* **Tipo:** Auditoría y trazabilidad / Seguridad.

### `RN-SIT-012`: Control de Acceso y Permiso de Creación de Código Único
* **Descripción:** La acción de crear un nuevo sitio mediante el botón "NUEVO" en la barra de acciones superior de la grilla de Códigos Únicos está restringida exclusivamente a usuarios con un rol operativo/gestor que posean el permiso explícito `crear codigo unico`. Si el usuario no cuenta con dicho permiso, el botón "NUEVO" no se renderiza en la interfaz. *(Ref. técnica: RN-SIT-SEC-001).*
* **Tipo:** Seguridad y Autorización RBAC / Condición de visibilidad.

### `RN-SIT-013`: Formato Decimal de Coordenadas Geográficas
* **Descripción:** Los campos de coordenadas geográficas `Latitud` y `Longitud` exigen formato numérico decimal con separador de punto (`.`), admitiendo valores con signo negativo (ej: `-13.123456`, `-8.12345645`). No se admiten comas (`,`) ni separadores de miles; de ingresarse un formato incorrecto, el sistema bloquea el guardado y emite el mensaje `MSG-SIT-ERR-006`. *(Ref. técnica: RN-SIT-VAL-001).*
* **Tipo:** Validación de sintaxis y formato / Formulario y Backend.

### `RN-SIT-014`: Cascada Jerárquica Geográfica
* **Descripción:** La selección territorial opera bajo estricta dependencia jerárquica en cascada:
  1. `Provincia` depende del `Departamento` seleccionado (catálogo oficial de 25 departamentos y 196 provincias).
  2. `Distrito` depende de la `Provincia` seleccionada (1,874 distritos).
  3. `Centro Poblado` depende del `Distrito` seleccionado, consumiendo el maestro relacional oficial de alta volumetría.
  Al cambiar un nivel superior en la jerarquía, se limpian y reinicializan automáticamente los selectores subordinados. *(Ref. técnica: RN-SIT-GEO-001).*
* **Tipo:** Comportamiento funcional en cascada / Integridad referencial.

### `RN-SIT-015`: Autocálculo Territorial de Ubigeo y Tipo de Zona
* **Descripción:** Al completarse la selección del `Centro Poblado`, el sistema resuelve y autocalcula automáticamente en modo solo lectura:
  - `Código Ubigeo`: Identificador oficial estandarizado de 10 dígitos numéricos (ej: `2403010001`).
  - `Tipo de zona`: Clasificación territorial categórica (`URBANA` o `RURAL`) derivada de la cartografía oficial del UBIGEO.
  El usuario no puede editar manualmente estos valores calculados. *(Ref. técnica: RN-SIT-GEO-002).*
* **Tipo:** Autocálculo de negocio / Integridad de datos territoriales.

### `RN-SIT-016`: Dependencia y Bloqueo de Mimetizado de Torre
* **Descripción:** El selector secundario `Mimetizado` depende estrictamente del valor seleccionado en `Mimetizado tipo`:
  - Si `Mimetizado tipo` = `NO REQUIERE` -> El selector `Mimetizado` se bloquea o fija automáticamente en su única opción válida: `NO APLICA`.
  - Si `Mimetizado tipo` = `2 A 5 METROS` -> Habilita únicamente: *Antenas dentro de cercos perimétricos, integradas en fachadas, dentro de paneles de lamas, dentro de estructuras prismáticas*.
  - Si `Mimetizado tipo` = `5 A 10 METROS` -> Habilita únicamente: *Antenas mimetizadas con radomos, tanque de agua, fachada, mástiles tubulares y antenas trisector*.
  - Si `Mimetizado tipo` = `MAS DE 10 METROS` -> Habilita únicamente: *Mimetizaciones naturales, uso de postes y antenas trisector*.
  - Si `Mimetizado tipo` = `PROVEEDOR DE INFRAESTRUCTURA PASIVA` -> Habilita únicamente: *Tipo iglesia, panel publicitario, tanque elevado, monopolos, tri-tower*. *(Ref. técnica: RN-SIT-TOR-001).*
* **Tipo:** Validación condicional / Cascada de infraestructura estructural.

### `RN-SIT-017`: Habilitación Condicional de Clasificación de Tercero
* **Descripción:** En la pestaña Propietario, en cualquiera de los componentes evaluados (`Infraestructura`, `Piso`, `Servidumbre de Paso`, `Suministro Eléctrico`), el campo selector `Clasificación tercero` se mantiene deshabilitado e inactivo por defecto. Se activa y vuelve visible/mandatorio únicamente cuando el campo `Tipo de Adquisición` del respectivo componente es seleccionado con el valor `Tercero`. Sus opciones son: *Persona Natural, Persona Jurídica, Organismo Gubernamental, Sector Defensa, Comunidad*. Si se selecciona otro tipo de adquisición, el campo se oculta/limpia. *(Ref. técnica: RN-SIT-OWN-001).*
* **Tipo:** Regla de activación condicional de formulario.

### `RN-SIT-018`: Validación Integral Multi-pestaña Transversal al Guardar
* **Descripción:** Al presionar el botón "GUARDAR", el sistema ejecuta la validación síncrona de obligatoriedad y formato de todos los campos mandatorios distribuidos a lo largo de las tres pestañas (`Resumen`, `Torre` y `Propietario`). Si existe al menos un campo obligatorio vacío o inválido en cualquier pestaña:
  1. Se bloquea la persistencia y la llamada al servicio de creación.
  2. Se emite el mensaje global de alerta `MSG-SIT-ERR-005`.
  3. Se señalan visualmente con borde rojo y texto de advertencia los controles infractores dentro de cada pestaña respectiva.
  No se permite el guardado parcial ni inconsistente. *(Ref. técnica: RN-SIT-VAL-002).*
* **Tipo:** Validación integral de negocio / Bloqueante de persistencia.


