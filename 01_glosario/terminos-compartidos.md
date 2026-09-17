# Términos Compartidos entre Dominios

> Este archivo contiene definiciones de negocio que aplican a múltiples dominios y que deben mantenerse consistentes en todo el ecosistema Docs-as-Code.

---

## 1. Itemplan
* **Nombre oficial:** Itemplan
* **Descripción:** Código único correlativo que identifica y brinda trazabilidad al ciclo de vida completo de una obra: cotización, OC, diseño, licencias, ejecución, liquidación y certificación.
* **Ámbitos de aplicación:** `fija`, `mas_despliegue`, `pangeaco`, `sites_inventory`.
* **Atributos mínimos:** `itemplanId` (UUID/string), `itemplanCode` (string legible), `planType`, `status`, `assignedRegion`, `relatedSiteCode` (opcional — referencia a `Código Único` en dominio Site), `parentItemplanId` (opcional — para jerarquías madre/hija).
* **Reglas de uso:** La lógica y validaciones operativas concretas por dominio deben residir en `01_glosario/dominios/<dominio>.md`.

---

## 2. Jerarquía de Itemplan (Madre / Hija) y OC Grupal
* **Itemplan Madre:** Registro maestro o contenedor que agrupa múltiples solicitudes u obras individuales para consolidar una única Orden de Compra (OC Grupal) en GETEC/SAP.
* **Itemplan Hija:** Registro individual asociado al Itemplan Madre que mantiene su propia trazabilidad de diseño, ejecución en campo y liquidación técnica independiente.
* **Regla de Consolidación:** La cotización de la Madre es la sumatoria de las cotizaciones de las Hijas. La certificación de la Madre se habilita una vez que las Hijas han completado su liquidación y validación individual.

---

## 3. Expediente de Diseño
* **Descripción:** Conjunto de documentos técnicos iniciales (planos, estudios TSS/FVT, memorias de cálculo, permisos y licencias LPE) necesarios para autorizar la ejecución de la obra.
* **Uso:** Requisito previo para pasar de planificación a ejecución; referenciado en el `Itemplan` como `designPackage`.

---

## 4. Expediente de Término y Liquidación
* **Descripción:** Documentación final que acredita la ejecución completa de la obra (actas de aceptación, planos As-Built, pruebas ATP, reportes fotográficos y Carta de Liquidación CL).
* **Uso:** Vinculado al `Itemplan` para procesos de cierre técnico y habilitación de la certificación financiera en SAP.

---

## 5. Partida y Baremo (Estructura PE / PI)
* **Partida:** Unidad mínima de costeo y cubicación de actividades de obra (mano de obra y materiales menores).
  - **Tipos:** Planta Externa (PE) asociada a tramo/proyecto/estación; Planta Interna (PI) asociada a central/nodo/edificio.
* **Baremo:** Catálogo maestro estandarizado de precios unitarios contractuales acordados con las Empresas Colaboradoras (EECC) para cada partida.
* **Atributos mínimos:** `codigoPartida`, `descripcion`, `unidadMedida`, `precioBaremo`, `montoEstimado`.

---

## 6. Solicitudes de Orden de Compra (OC)
* **Solicitud de Creación OC:** Trámite formal gestionado por HubLean hacia GETEC/SAP para reservar presupuesto y emitir la PO inicial tras la cotización aprobada.
* **Solicitud de Edición / Adenda OC:** Trámite de ajuste presupuestario cuando el monto final liquidado supera o difiere de la cotización original.
* **Solicitud de Certificación OC:** Trámite de liquidación económica final para habilitar el pago a la EECC tras la firma del Acta de Certificación.

---

## 7. Acta de Certificación
* **Descripción:** Documento digital formal vinculante suscrito por los representantes autorizados de Integratel y la Empresa Colaboradora (Firmantes) que valida la conformidad de los trabajos ejecutados.
* **Efecto:** Dispara la atención de la Solicitud de Certificación en GETEC/SAP para el pago de la factura correspondiente.

---

## 8. Dashboard y Control de Obra (Reportería y Analítica)
* **Dashboard Control de Obra:** Módulo analítico y de seguimiento macro para supervisar la cartera de obras en HubLean, proporcionando métricas agregadas (conteo de Itemplans y montos en S/.) y trazabilidad en tiempo real por estado del ciclo de vida.
* **Situación Fija:** Vista agregada y reporte macro de todas las obras y proyectos pertenecientes al dominio de Red Fija (Planta Externa, Planta Interna, Rutas, Sisegos, Emergencias, Mayorista, Cableado de Edificios, Monetización, OC Grupal, Obra Pública).
* **Situación +Despliegue:** Vista agregada y reporte macro de todas las obras pertenecientes al dominio Más Despliegue (Plan Obra 2.1), abarcando obras de infraestructura móvil y despliegues de red.
* **Reporte Detalle:** Extracción granular en formato Excel (`.xlsx`) que lista individualmente cada Itemplan con sus atributos de negocio (montos cotizados/liquidados, OCs, cestas, fechas y responsables) para conciliación contable y operativa.

---

## 9. Matriz de Estados de Firma (`idEstadoFirma`) y Trazabilidad (Certificación / OPEX)

* **Ámbito de Aplicación:** Homogéneo para **Red Fija (`obra2.0` / `gics_sisego_db`)** y **MAS Despliegue (`obra2.1` / `transporte_db`)**.
* **Tabla de Referencia:** `estado_firma` y `log_solicitud_firma`.

| ID (`idEstadoFirma`) | Nombre de Estado (`estadoFirmaDesc`) | Rol / Responsable Acción | Descripción Operativa |
| :-: | :--- | :--- | :--- |
| **1** | `PENDIENTE EECC` | Empresa Colaboradora (EECC) | Solicitud generada a la espera de la firma inicial del contratista / EECC. |
| **2** | `ATENDIDO EECC` | Jefe / Representante EECC | La EECC ha firmado y validado la solicitud. Habilita la revisión del supervisor. |
| **3** | `ATENDIDO SUPERVISOR` | Supervisor TDP / Integratel | Supervisor otorga su firma de conformidad técnica tras la inspección de evidencias. |
| **4** | `ATENDIDO JEFE OBRA` | Jefe de Obra / Jefe TDP | El Jefe de Obra / Zonal valida el presupuesto y firma la aprobación táctica. |
| **5** | `ATENDIDO GERENTE` | Gerente de Área | Firma final y aprobación gerencial completa. |
| **6** | `RECHAZADO` | Cualquiera de los Niveles | La solicitud fue rechazada u observada en alguno de los niveles del flujo. |

* **Reglas de Negocio:** Gobernadas por `RN-GLO-007` y `RN-GLO-005`.

---

## 10. Gobernanza
* Cambios a los términos compartidos requieren acuerdo entre los Product Owners de `fija`, `mas_despliegue`, `pangeaco` y `sites_inventory`.

