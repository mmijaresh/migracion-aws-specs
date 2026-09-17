# Catálogo Central: Reglas de Negocio Globales (RN-GLO)

> Archivo centralizado con reglas de negocio transversales aplicables a todo el ecosistema HubLean, Plan de Obras 2.0/2.1 y Site Inventory.

---

### `RN-GLO-001`: Secuencia Obligatoria de Estados del Itemplan
* **Descripción:** El ciclo de vida de un Itemplan en red fija y despliegue debe seguir estrictamente la secuencia de estados de la máquina de estados: `REGISTRADO` $\rightarrow$ `EN APROBACIÓN` $\rightarrow$ `PDT. OC` $\rightarrow$ `EN OBRA` $\rightarrow$ `PRE-LIQUIDADO` $\rightarrow$ `TERMINADO` $\rightarrow$ `EN CERTIFICACIÓN` $\rightarrow$ `CERTIFICADO`. No se permite el salto arbitrario de etapas.
* **Tipo / Severidad:** Regla Global / Bloqueante de Transición.

### `RN-GLO-002`: Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)
* **Descripción:** Toda operación transaccional (alta de obra, validación de cotización, terminación de liquidación, firma digital y carga masiva de OC) exige la validación previa del token de autenticación JWT y la posesión activa del rol y scope correspondiente según la matriz definida en [`01_glosario/dominios/usuarios.md`](../dominios/usuarios.md).
* **Tipo / Severidad:** Seguridad / Autenticación y Autorización.

### `RN-GLO-003`: Hitos Documentales y Expedientes Obligatorios
* **Descripción:** Para avanzar de planificación a ejecución física, el Itemplan debe contar con el `Expediente de Diseño` aprobado (cuando aplique). Para el cierre contable y certificación financiera debe existir el `Expediente de Término` con As-Built, protocolos ATP y comprobantes de liquidación.
* **Tipo / Severidad:** Calidad Documental / Bloqueante.

### `RN-GLO-004`: Interacción Económica Asíncrona (GETEC / SAP / RPA)
* **Descripción:** Toda transacción de compromiso financiero, modificación de posiciones o registro de pago contable con SAP ERP debe realizarse de forma asíncrona mediante encolamiento de solicitudes en HubLean y reconciliación de respuestas masivas procesadas por GETEC o robots RPA.
* **Tipo / Severidad:** Integración / Arquitectura Asíncrona.

### `RN-GLO-005`: Circuito Universal Jerárquico de Firmas Digitales
* **Descripción:** La suscripción del Acta de Certificación en todos los dominios de obra exige el estricto cumplimiento del orden secuencial de cuatro niveles de aprobación:
  $$\text{Nivel 1: Jefe EECC} \longrightarrow \text{Nivel 2: Supervisor Integratel} \longrightarrow \text{Nivel 3: Jefe TDP} \longrightarrow \text{Nivel 4: Gerente TDP}$$
  Ningún firmante superior puede suscribir si el nivel previo no ha emitido su firma electrónica.
* **Tipo / Severidad:** Gobernanza de Aprobaciones / Bloqueante.

### `RN-GLO-006`: Estándar de Archivos y Límites de Carga
* **Descripción:** Todos los sustentos técnicos, licencias, planos, memorias descriptivas y evidencias de obra adjuntadas en formularios modales deben cumplir estrictamente con los formatos permitidos (`.pdf, .doc, .docx, .xls, .xlsx, .zip, .ppt, .pptx`) y no superar el tamaño máximo individual de **10 MB** (10,485,760 bytes).
* **Tipo / Severidad:** Validación de Infraestructura / Almacenamiento.

### `RN-GLO-007`: Matriz Estándar de Estados de Firma y Trazabilidad en Certificación y OPEX
* **Descripción:** Para todos los procesos de certificación, adendas y aprobación de solicitudes OPEX (homogéneo para **Red Fija / gics_sisego_db** y **MAS Despliegue / transporte_db**), el ciclo de vida de la firma registrado en `estado_firma` debe seguir la secuencia estándar:
  $$1 \text{ (PENDIENTE EECC)} \longrightarrow 2 \text{ (ATENDIDO EECC)} \longrightarrow 3 \text{ (ATENDIDO SUPERVISOR)} \longrightarrow 4 \text{ (ATENDIDO JEFE OBRA)} \longrightarrow 5 \text{ (ATENDIDO GERENTE)}$$
  Cualquier rechazo o devolución por cualquiera de los niveles conmuta el estado inmediatamente a `6 (RECHAZADO)`.
* **Trazabilidad Cronológica:** Toda marca de tiempo `fechaRegistro` en `log_solicitud_firma` debe ser estrictamente ascendente ($\text{Fecha}_{EECC} < \text{Fecha}_{Supervisor} < \text{Fecha}_{Jefe} < \text{Fecha}_{Gerente}$).
* **Mapeo DB:**
  - Red Fija (`obra2.0`): `gics_sisego_db.log_solicitud_firma` y `gics_sisego_db.estado_firma`.
  - MAS Despliegue (`obra2.1`): `transporte_db.log_solicitud_firma` y `transporte_db.estado_firma`.
* **Tipo / Severidad:** Gobernanza de Aprobaciones / Trazabilidad Transaccional.

---

## Reglas Específicas de Reportería y Dashboards (RN-REP)

### `RN-REP-001`: Segregación de Vistas por Dominio
* **Descripción:** El tablero de Situaciones / Control de Obra debe aislar e independizar totalmente la información agregada del dominio Fija respecto a la de +Despliegue mediante pestañas exclusivas, evitando la mezcla de tipologías de obra o presupuestos en los análisis macro.
* **Tipo / Severidad:** Gobernanza de Datos / Segregación Funcional.

### `RN-REP-002`: Consistencia e Integridad de Agregación
* **Descripción:** Los montos (S/.) y conteo de obras mostrados en las celdas de la matriz resumen deben coincidir con exactitud matemática con la sumatoria de las filas del reporte detallado exportable en Excel bajo los mismos parámetros de filtrado.
* **Tipo / Severidad:** Integridad de Datos / Validación de Reportería.

### `RN-REP-003`: Seguridad y Restricción de Visibilidad por Perfil
* **Descripción:** Los usuarios autenticados con rol de Empresa Colaboradora (`ROLE_EECC`) solo pueden visualizar y filtrar datos correspondientes a su razón social y contratos asignados. Los usuarios de Integratel y TDP poseen permisos para acceder a la vista consolidada multi-contrata.
* **Tipo / Severidad:** Seguridad / Control de Acceso RBAC.

### `RN-REP-004`: Optimización de Consultas Analíticas (Read-Models)
* **Descripción:** La vista resumen del dashboard debe alimentarse exclusivamente a partir de modelos de lectura agregados y vistas materializadas (Read-Models en Aurora PostgreSQL) actualizados asíncronamente mediante eventos Kafka, prohibiendo consultas transaccionales pesadas que impacten las operaciones en curso.
* **Tipo / Severidad:** Arquitectura / Rendimiento y Escalabilidad.

