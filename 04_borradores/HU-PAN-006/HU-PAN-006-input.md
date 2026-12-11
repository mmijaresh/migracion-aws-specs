---
id: HU-PAN-006
title: Descarga y Visualización de Documentos de Actas Oficiales de Obra
epic: HL-PAN-001 Consulta y Trazabilidad Histórica de Obras Madre (Itemplan Madre)
domain: pangeaco
bounded_context: pangeaco
shared_dependencies:
  - usuarios
prerequisites:
  - HU-PAN-001
applicable_business_rules:
  - RN-PAN-002
  - RN-PAN-003
  - RN-PAN-005
  - RN-PAN-012
  - RN-GLO-002
  - RN-GLO-005
status: Validado_Funcional
priority: Medium
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `pangeaco` (PangeaCo / Gestión de Obra Madre)  
> **Fecha de Traspaso:** 2026-11-11  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó, aclaró y confirmó en su levantamiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, dejada como ejemplo genérico `(Ej: ...)` o inconsistencias que el funcional debe precisar.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-PAN-006`  
  *(✅ Identificado formalmente en la Matriz de Dominio y en el Story Map de la Épica Madre `HL-PAN-001`: Consulta y Trazabilidad Histórica de Obras Madre).*
- **Título de la Historia:** Descarga y Visualización de Documentos de Actas Oficiales de Obra  
  *(✅ Título validado en Story Map y en la Matriz de Dominio).*
- **Sistema Origen (Legacy):** PangeaCo (Plan de Obras / HubLean)  
  *(✅ Identificado en el código fuente legacy y en las evidencias visuales As-Is).*
- **Módulo Funcional:** Gestión de Obra Madre / Consulta de Obra Madre  
  *(✅ Módulo indicado en la consola operativa de gestión de despliegue).*
- **Rol de Usuario (Como):**  
  - Como **Gestor de Obras / Control de Despliegue Pangea**: Para acceder y descargar de manera ágil el documento oficial de acta de obra en formato digital como respaldo técnico ante revisiones contractuales o auditorías de campo.  
  - Como **Gestor de Empresa Colaboradora (EECC)**: Para descargar y verificar el expediente del acta de obra debidamente certificada correspondiente a los proyectos asignados a su contrata.  
  - Como **Jefatura de Obra / Gerencia**: Para fiscalizar y disponer del documento probatorio que sustenta las liquidaciones económicas y los pagos autorizados hacia las contratas.  
  - Como **Auditor Técnico / Control de Calidad**: Para cotejar la inmutabilidad documental del acta física o digitalizada archivada frente a las firmas registradas en el circuito de aprobación.  
  *(✅ Roles validados en la Matriz de Actores y Permisos RBAC).*
- **Acción / Necesidad (Quiero):** Disponer en la bandeja principal de obras madre de una acción directa de descarga que permita obtener el archivo del Acta Oficial de Obra (en formato digital PDF o archivo comprimido histórico de sustento) custodiado en el repositorio de almacenamiento cloud de la plataforma, contando con validación automática de disponibilidad que mantenga el botón habilitado cuando la obra posea acta emitida o muestre un estado deshabilitado con mensaje explicativo ("Sin Acta") cuando el expediente aún no haya sido generado, aplicando estrictos controles de seguridad multitenant y garantizando una descarga directa y 100% de solo lectura que preserve la inmutabilidad del archivo original sin requerir modales de previsualización intermedia.  
  *(✅ Elicitado a partir de la consola legacy y del levantamiento funcional).*
- **Valor / Beneficio (Para):** Proporcionar acceso inmediato, seguro y confiable al sustento legal y contractual de culminación de las obras, eliminando trámites manuales de solicitud de archivos, previniendo la alteración o pérdida de documentación histórica y garantizando que las consultas no provoquen efectos secundarios sobre el repositorio cloud ni sobre el estado operativo de las obras en AWS.  
  *(✅ Beneficio de negocio establecido).*

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  En el modelo operativo de PangeaCo, una vez culminada la ejecución técnica de las obras hijas y superada la liquidación de partidas en campo, se formaliza el Acta de Obra sobre la Obra Madre (`RN-PAN-002`). Este documento oficial certifica que los trabajos cumplen con los estándares de ingeniería requeridos y habilita la posterior certificación económica y facturación de la Orden de Compra. Durante el ciclo de vida del proyecto, el acta firmada por las tres instancias de aprobación (Contratista EECC, Jefatura de Obra y Gerencia) se custodia digitalmente en el repositorio cloud. Los supervisores de despliegue, jefaturas y contratas requieren consultar y descargar con frecuencia este archivo para validar actas de entrega, sustentar expedientes ante entidades regulatorias o atender auditorías financieras. En la migración a AWS, la descarga se implementa como un servicio seguro de solo lectura que entrega el documento directamente al usuario, garantizando la inmutabilidad del expediente histórico.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario se encuentra autenticado en la plataforma y visualiza los registros en la bandeja principal de Consulta Itemplan Madre (`HU-PAN-001`), habiendo aplicado opcionalmente filtros de búsqueda por obra, proyecto o subproyecto. En la grilla tabular, localiza la obra madre a consultar e identifica en la columna de acciones el botón representativo de descarga de acta.
- **Paso posterior en la operación (✅ Entregado):**  
  Al pulsar el botón de descarga en una fila que cuenta con acta, el navegador inicia directamente la descarga forzada del archivo (PDF o comprimido .zip / .rar) con la nomenclatura normalizada del expediente, sin requerir modal de previsualización intermedia. El usuario permanece en la bandeja principal (`HU-PAN-001`), pudiendo continuar con la revisión de otras obras o consultar los modales complementarios de trazabilidad (desglose de hijas `HU-PAN-002`, historial de estados `HU-PAN-003`, circuito de firmas de actas `HU-PAN-004` o historial de órdenes de compra `HU-PAN-005`).
- **Premisa de Estado Operativo:**  
  La descarga del documento está condicionada a la existencia previa del archivo de acta en el repositorio cloud de la plataforma (`RN-PAN-012`). Si una Obra Madre se encuentra en fases preliminares (`REGISTRADO`, `LIQUIDADO`) y aún no cuenta con acta oficial emitida, la acción de descarga se muestra deshabilitada con un indicador informativo de "Sin Acta" y tooltip explicativo (`MSG-PAN-003`), evitando llamadas fallidas. Por política de segregación multitenant (`RN-GLO-002`), los usuarios pertenecientes a una Empresa Colaboradora solo pueden descargar actas de las obras asignadas a su contrata, mientras que los perfiles centrales y de auditoría tienen acceso a nivel nacional.

*(Para el modelado formal y diagrama E2E de interacción, consultar el flujo oficial versionado: [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)).*

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Bandeja: Botón "Descargar Acta"** | Botón de acción con ícono de descarga | No aplica | Disparador ubicado en la columna de acciones de la bandeja principal (`HU-PAN-001`). Cuando la obra registra acta oficial emitida, el botón se presenta activo y habilitado. Al presionarlo, genera un enlace de descarga seguro y transfiere el archivo de forma directa al equipo local del usuario. | ✅ Dato entregado. |
| **Bandeja: Indicador "Sin Acta" (Deshabilitado)** | Botón de acción deshabilitado / Insignia informativa | No aplica | Cuando la obra madre consultada no registra acta emitida en el repositorio, el botón se muestra en estado inactivo o atenuado, impidiendo el clic y exhibiendo un texto de ayuda flotante (tooltip). | ✅ Dato entregado. |
| **Bandeja: Tooltip de Ayuda Flotante** | Microtexto informativo contextual | No | Al pasar el cursor sobre el botón activo muestra "Descargar acta oficial". Al pasar sobre el botón inactivo muestra "El documento de acta oficial aún no ha sido emitido para esta obra". | ✅ Dato entregado. |
| **Notificación: Alerta de Descarga en Progreso** | Mensaje flotante temporal (Toast) | No | Al pulsar la acción en una obra habilitada, muestra un mensaje temporal en la esquina de la pantalla confirmando el inicio de la transferencia segura del documento. | ✅ Dato entregado. |
| **Documento: Archivo de Acta Descargado** | Archivo digital (.pdf, .zip, .rar) | **Sí** | Transferencia y descarga directa al navegador del usuario conservando el formato y extensión del archivo registrado (predominantemente `.pdf`, o excepcionalmente `.zip` / `.rar` en expedientes legados), con nomenclatura normalizada `Acta_{codigo_obra_madre}.{ext}` sin modal de previsualización intermedia. | ✅ Dato entregado: Descarga directa confirmada sin modal de previsualización, operando de manera transparente e independiente del formato de archivo. |
| **Notificación: Alerta de Documento No Disponible** | Mensaje flotante de advertencia (Toast) | No | Si el archivo registrado en el repositorio documental no se encuentra accesible o el enlace temporal ha expirado, despliega notificación informativa de advertencia sin romper la navegación de la bandeja. | ✅ Dato entregado. |
| **Control de Acceso Multitenant (EECC)** | Validación de seguridad en sesión | **Sí** | Valida de forma transparente que el usuario pertenezca a la contrata asignada a la obra madre antes de autorizar la entrega del documento. En caso contrario, deniega la acción. | ✅ Dato entregado. |

> 🚫 **Fuera de Alcance para esta HU:**
> - Formularios o mecanismos para cargar, subir o registrar nuevas actas firmadas (funcionalidad operativa transaccional legacy excluida).
> - Sustitución, edición o reemplazo de archivos de actas previamente archivados.
> - Circuito de firma digital y validación multinivel de actas (corresponde a la historia especializada de auditoría `HU-PAN-004`).
> - Validación y aprobación de costos de certificación asociados al acta (funcionalidad operativa excluida).
> - Emisión, generación o modificación de solicitudes de Órdenes de Compra vinculadas (corresponde a `HU-PAN-005` y módulos financieros).
> - Proceso de cancelación de obras o carga de documentos de baja de proyectos.
> - Eliminación física o depuración de expedientes documentales en el repositorio cloud.

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-PAN-002`** | **Certificación Económica Centralizada** | El Acta Oficial de Obra se emite y consolida a nivel de la Obra Madre, constituyendo el respaldo formal de las obras hijas que la componen. La descarga se gestiona sobre la entidad rectora. | ✅ Validado. |
| **`RN-PAN-003`** | **Aprobación Multinivel para Acta IP Madre** | El documento de acta oficial descargable corresponde al expediente formal generado tras completarse la cadena jerárquica de aprobaciones multinivel (EECC, Jefatura de Obra, Gerencia). | ✅ Validado. |
| **`RN-PAN-005`** | **Inmutabilidad Estricta en Consulta Histórica** | La acción de consulta y descarga del documento de acta es 100% de solo lectura e idempotente, garantizando cero modificaciones sobre la base de datos y cero efectos colaterales sobre el archivo original. | ✅ Validado. |
| **`RN-PAN-012`** | **Disponibilidad y Descarga Segura de Documento de Acta Oficial** | La acción de descarga directa está condicionada a la existencia física y formal del acta en el repositorio cloud. En obras sin acta emitida, el control se muestra deshabilitado con mensaje explicativo. La descarga opera de manera directa para cualquier formato registrado (.pdf, .zip, .rar) de forma transparente. | ✅ Validado. |
| **`RN-GLO-002`** | **Segregación Multitenant por EECC / RBAC** | Si el usuario pertenece a una Empresa Colaboradora, únicamente puede descargar las actas de las obras asociadas a su empresa. Los roles centrales y de auditoría tienen visibilidad y descarga a nivel nacional. | ✅ Validado. |
| **`RN-GLO-005`** | **Circuito Universal Jerárquico de Firmas Digitales** | El documento oficial de acta de certificación exige la conformidad previa de todas las instancias del circuito de firmas autorizadas. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:**  
  - `MSG-PAN-007`: *"Iniciando descarga segura del documento de acta oficial..."* (Notificación flotante informativa al disparar la descarga).
- **Mensaje de Confirmación (Modal):** No aplica (la acción es una descarga directa de solo lectura que no altera el estado de la obra ni sus datos).
- **Mensajes de Error y Bloqueo:**
  - `MSG-PAN-003`: *"El documento de acta oficial aún no ha sido emitido o se encuentra en proceso de aprobación."* (Texto de ayuda en tooltip cuando el botón se encuentra inactivo).
  - `MSG-PAN-008`: *"El documento de acta oficial no se encuentra disponible temporalmente en el repositorio de almacenamiento cloud o el enlace ha caducado."* (Notificación de error si el archivo no puede recuperarse).
  - `MSG-ERR-001`: *"No cuenta con los permisos necesarios para consultar o descargar el documento de acta de esta obra."* (Denegación por control de seguridad multitenant).
  - `MSG-PAN-005`: *"Ha excedido el tiempo de espera en la consulta. Por favor intente nuevamente."* (Alerta por degradación de conectividad o demora en respuesta).
- ⚠️ **Mensajes sugeridos faltantes:** Ninguno pendiente. El catálogo oficial cubre la totalidad de eventos de descarga directa y bloqueo.

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Disparador de Descarga de Acta en Bandeja Principal As-Is
* **Archivo local:** [`assets/listado_gestion_obra_madre_pangeaco.png`](assets/listado_gestion_obra_madre_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Vista panorámica de la consola principal de Consulta de Obra Madre (`HU-PAN-001`). En la primera columna ("ACCIÓN") de cada fila de la grilla de obras, se exhibe la botonera de acciones donde se ubica el botón con ícono de descarga ("Descargar acta") para aquellas obras que disponen de un expediente de acta registrado. Para las obras sin acta registrada, el botón no se activaba en el sistema legacy.
* **Comportamiento esperado en el nuevo sistema:**  
  Mantener la ubicación del control de descarga en la columna de acciones de la bandeja tabular, implementando el estado deshabilitado ("Sin Acta") con tooltip contextual para aquellas filas que no tengan documento emitido, asegurando una experiencia de usuario clara e intuitiva.

### Referencia Visual 02: Circuito de Aprobación de Acta que Origina el Documento Oficial
* **Archivo local:** [`assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png`](assets/modal_log_aprobacion_acta_gestion_obra_madre_pangeaco.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada por el funcional):**  
  Ventana modal de auditoría de firmas de acta (`HU-PAN-004`) correspondiente a una Obra Madre. Exhibe la secuencia de aprobaciones multinivel atendidas por la Empresa Colaboradora, Jefatura de Obra y Gerencia. La culminación exitosa de este circuito de validación da origen al expediente digital del acta que es descargado a través de la presente funcionalidad (`HU-PAN-006`).
* **Comportamiento esperado en el nuevo sistema:**  
  Asegurar la consistencia integral entre la información de las firmas expuestas en el modal de auditoría y el contenido del documento PDF descargado desde la bandeja principal.

---

## 7. Referencias Documentales y Trazabilidad

- **Path Sistema Actual (Legacy):** `/dashboard/getConsultaItemMadre`  
- **Jira / Ticket Origen:** `HL-PAN-001 / REQ-PAN-006`  
- **Figma / UX:** `⚠️ [FALTA AGREGAR / POR DEFINIR]` (Pendiente enlace a especificación de diseño To-Be en Figma)  
- **Matriz de Procesos y Operaciones:** [`02_contexto/matrices/matriz_pangeaco.csv`](../../02_contexto/matrices/matriz_pangeaco.csv) (Fila 7, `HU-PAN-006`)  
- **Flujo de Negocio E2E Oficial:** [`02_contexto/flujos/pangeaco/consulta_obra_madre.md`](../../02_contexto/flujos/pangeaco/consulta_obra_madre.md)  
- **Glosario del Bounded Context:** [`01_glosario/dominios/pangeaco.md`](../../01_glosario/dominios/pangeaco.md)  
- **Catálogo de Reglas de Negocio:** [`01_glosario/reglas_negocio/pangeaco.md`](../../01_glosario/reglas_negocio/pangeaco.md) y [`01_glosario/reglas_negocio/globales.md`](../../01_glosario/reglas_negocio/globales.md)  

