# Dominio de Negocio: Más Despliegue (`mas_despliegue` / `+Despliegue`)

> **Identificador Canónico de Dominio:** `mas_despliegue` (Alias de negocio: `+Despliegue`, `despliegue`)  
> **Prefijo Oficial de Reglas:** `RN-MAS-XXX`  
> **Prefijo Oficial de Mensajes:** `MSG-MAS-XXX`  
> **Prefijo Oficial de Historias:** `HU-MAS-XXX`  
> **Microservicio Destino en AWS:** `ms-obras-mas-despliegue`  
> **Flujo Oficial de Referencia:** [`02_contexto/flujos/mas_despliegue/obras_despliegue.md`](../../02_contexto/flujos/mas_despliegue/obras_despliegue.md) (`FLUJO-MAS-DESPLIEGUE`)  
> **Catálogo de Reglas:** [`01_glosario/reglas_negocio/mas_despliegue.md`](../reglas_negocio/mas_despliegue.md)  
> 
> 📌 **Nota de Desambiguación Terminológica:**  
> - **Dominio `mas_despliegue` (+Despliegue):** Corresponde al Bounded Context de gestión del ciclo de vida de obras de despliegue móvil y PIN en HubLean / Plan Obra 2.1.  
> - **Rol/Área `Despliegue` en `sites_inventory`:** En el macroproceso de Búsqueda y Saneamiento (B&S), *"Despliegue"* representa al equipo/actor de TDP encargado de la asignación de Torreros y evaluación de viabilidad de candidatos (ver [`01_glosario/dominios/usuarios.md`](usuarios.md)).

---

## 1. Alcance y Contexto del Dominio

El dominio **Más Despliegue (`mas_despliegue` / `+Despliegue`)** gobierna el ciclo de vida de obras de infraestructura de telecomunicaciones de red fija y planta interna (PIN) gestionadas bajo la suite **Plan Obra 2.1 / HubLean**. Coordina integralmente la interacción operativa entre:
* **Integratel (Gestor de Red):** Alta de obras, validación económica de cotizaciones, inspección técnica de liquidaciones y terminación de obras.
* **Empresas Colaboradoras (EECC):** Cotización de partidas de mano de obra y materiales, ejecución física en campo, liquidación de POs y carga de evidencias fotográficas.
* **GETEC (Gestión Económica):** Intermediación con SAP ERP para emisión de órdenes de compra, adendas de edición y certificaciones de pago.
* **Firmantes Digitales:** Suscripción secuencial obligatoria del Acta de Certificación.

---

## 2. Glosario de Términos y Módulos Operativos

### 2.1 Módulos del Sistema Plan Obra 2.1 / HubLean
* **`Registro Obra Pin`:** Módulo y formulario de alta utilizado por el gestor de Integratel para crear obras de Planta Interna e iniciar el Itemplan. Exige la parametrización de 9 campos obligatorios (`Proyecto`, `Subproyecto`, `Fase`, `Contrato Padre`, `Proveedor`, `Contrato Marco`, `Código Sitio`, `Descripción` y `Fecha Prev. Ejecución`).
* **`Consulta +Despliegue`:** Bandeja central unificada de consulta donde las EECC cargan sus cotizaciones y liquidan sus órdenes de trabajo, y donde Integratel realiza la validación de cotizaciones.
* **`Bandeja Validación`:** Módulo exclusivo para el gestor de Integratel destinado a la revisión de obras pre-liquidadas, descarga de evidencias técnicas y ejecución del dictamen de aprobación (`Terminar obra`) o rechazo (`Rechazar`).
* **`Bandeja de Firmas Digitales`:** Módulo de suscripción electrónica donde los firmantes autorizados del subproyecto (Jefe EECC, Supervisor, Jefe TDP, Gerente TDP) revisan y firman el Acta de Certificación.
* **`Atención Masiva de Orden de Compra`:** Mecanismo de interfaz y carga masiva mediante archivos planos utilizado por GETEC para importar a HubLean los resultados transaccionales de SAP (Creación OC, Edición OC y Certificación).

### 2.2 Conceptos Transaccionales y de Negocio
* **`Itemplan`:** Código alfanumérico único correlativo (ej: `26-3510900001`) asignado al crearse la obra, que mantiene la trazabilidad y estado durante todo el ciclo de vida.
* **`Cesta`:** Agrupador económico y presupuestario generado en SAP ERP asociado a la solicitud de Creación de Orden de Compra.
* **`PO (Purchase Order / Posición de Orden)`:** Posición individual de compra vinculada a partidas específicas de mano de obra o materiales dentro del Itemplan.
* **`Site Inventory`:** Sistema corporativo maestro de inventario de sitios y ubicaciones geográficas de infraestructura donde se instalan equipos y centrales.
* **`VR (Vale de Reserva)`:** Documento de reserva y despacho logístico de materiales requeridos para la ejecución de la obra.

---

## 3. Máquina de Estados del Itemplan

```mermaid
stateDiagram-v2
    [*] --> REGISTRADO : Registro Obra Pin
    REGISTRADO --> EN_APROBACION : Cotización EECC
    EN_APROBACION --> REGISTRADO : Rechazo Cotización
    EN_APROBACION --> PDT_OC : Validación Cotización
    PDT_OC --> EN_OBRA : Atención Creación OC (SAP)
    EN_OBRA --> PRE_LIQUIDADO : Liquidación POs y Evidencias
    PRE_LIQUIDADO --> EN_OBRA : Rechazo Liquidación
    PRE_LIQUIDADO --> TERMINADO : Terminar Obra (Aprobación)
    TERMINADO --> EN_CERTIFICACION : Firmas Completadas y Edición Atendida
    EN_CERTIFICACION --> CERTIFICADO : Carga Código Certificación (SAP)
    CERTIFICADO --> [*] : Cierre de Obra
```

---

## 4. Catálogo Oficial de Mensajes del Sistema (`MSG-MAS`)

### 4.1 Mensajes de Validación y Error (`MSG-MAS`)
| Código | Tipo | Texto Oficial del Mensaje | Regla Asociada | Contexto Operativo |
| :--- | :---: | :--- | :---: | :--- |
| `MSG-MAS-001` | Error | `Todos los campos obligatorios del formulario Registro Obra Pin deben ser completados con valores válidos.` | `RN-MAS-001` | Formulario de alta de Itemplan |
| `MSG-MAS-002` | Info | `La cotización ha sido rechazada. El Itemplan retorna al estado REGISTRADO para corrección de la EECC.` | `RN-MAS-002` | Módulo Consulta +Despliegue |
| `MSG-MAS-003` | Error | `El archivo de carga masiva de OC debe incluir Cód. Solicitud, Cesta, Orden de Compra y Monto SAP válidos.` | `RN-MAS-003` | Atención Masiva de OC (GETEC) |
| `MSG-MAS-004` | Error | `Debe liquidar las POs de mano de obra y adjuntar las evidencias documentales requeridas para liquidar.` | `RN-MAS-004` | Liquidación de obra (EECC) |
| `MSG-MAS-005` | Alerta | `La liquidación ha sido rechazada por el gestor. El Itemplan retorna al estado EN OBRA para re-liquidación.` | `RN-MAS-005` | Bandeja Validación (Integratel) |
| `MSG-MAS-006` | Info | `Se ha generado automáticamente la solicitud de EDICIÓN OC por diferencia de montos entre cotización y liquidación.` | `RN-MAS-006` | Terminación de obra |
| `MSG-MAS-007` | Error | `No se puede firmar el acta; se requiere la firma previa del firmante de nivel anterior en la secuencia jerárquica.` | `RN-MAS-007` | Bandeja de Firmas Digitales |
| `MSG-MAS-008` | Alerta | `La certificación se encuentra en espera de atención de la solicitud de Edición de OC en SAP.` | `RN-MAS-008` | Sincronización de certificación |
| `MSG-MAS-009` | Error | `La descripción de la obra no debe contener espacios en los extremos ni caracteres especiales.` | `RN-MAS-009` | Normalización y sanitización de texto |
| `MSG-MAS-010` | Error | `Debe completar la totalidad de campos obligatorios requeridos para la modalidad de presupuesto seleccionada (OPEX o CAPEX).` | `RN-MAS-010` | Validación presupuestaria excluyente |
| `MSG-MAS-011` | Error | `Debe seleccionar un Ítem Plan Grupal válido y activo al marcar la opción de OC Grupal.` | `RN-MAS-011` | Asociación a Itemplan Madre |
| `MSG-MAS-012` | Error | `El código de sitio {codigo_sitio} no fue encontrado en Site Inventory o se encuentra inactivo.` | `RN-SIT-001` | Consulta e integración con Site Inventory |

### 4.2 Mensajes de Confirmación (`MSG-MAS-CNF`)
| Código | Tipo | Texto Oficial del Mensaje | Contexto Operativo |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-CNF-001` | Confirmación | `¿Está seguro de que desea registrar la obra para el proyecto {proyecto} y sitio {codigo_sitio}?` | Modal previo al guardado formal del Itemplan |

### 4.3 Mensajes de Éxito (`MSG-MAS-SUC`)
| Código | Tipo | Texto Oficial del Mensaje | Contexto Operativo |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-SUC-001` | Éxito | `La obra ha sido registrada exitosamente con el código correlativo {codigo_obra} en estado REGISTRADO.` | Confirmación de persistencia y asignación de correlativo |

