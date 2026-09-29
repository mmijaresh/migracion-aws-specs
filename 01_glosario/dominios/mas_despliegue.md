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
* **`Mantenimiento de Subproyectos (Tab Móvil)`:** Módulo administrativo en HubLean (`HubLean -> Mantenimiento -> Subproyecto -> Tab MÓVIL`) para parametrizar la configuración técnica, SLA de ejecución (`30/60/90 days`), jerarquía de firmantes digitales, cupos planificados anuales y banderas operativas de obras móviles en Más Despliegue.

### 2.2 Conceptos Transaccionales y de Negocio
* **`Itemplan`:** Código alfanumérico único correlativo (ej: `26-3510900001`) asignado al crearse la obra, que mantiene la trazabilidad y estado durante todo el ciclo de vida.
* **`Subproyecto Móvil`:** Unidad funcional y técnica de segundo nivel subordinada a un Proyecto Padre de Más Despliegue, que define reglas de costeo, estaciones técnicas admitidas, SLA, imputación presupuestaria (CAPEX/OPEX), integración con Site Inventory y circuito de firmas digitales para despliegues móviles.
* **`OC Bolsa (Orden de Compra Bolsa)`:** Modalidad operativa y presupuestal donde un Itemplan contenedor único actúa como bolsa financiera que financia y agrupa múltiples ítems o actividades hijas, administrando el consumo bajo una única cesta global en lugar de emitir órdenes de compra independientes por cada ítem derivado.
* **`Código Sitio`:** Identificador alfanumérico único maestro (también referenciado como `Código de Sitio`) gestionado por el sistema corporativo *Site Inventory* que referencia una estación o nodo de telecomunicaciones. Cuando la opción `Código Sitio` está activa en el subproyecto, su existencia y validación en Site Inventory es obligatoria para registrar obras móviles.
* **`Sisego Móvil`:** Modalidad operativa en Más Despliegue donde la obra tramita bajo el circuito de cotización y requerimientos del sistema corporativo SISEGO para clientes o enlaces específicos.
* **`Posición 1 Forzada (PO = 1)`:** Parámetro de opciones adicionales que fija de forma invariable la posición de la orden de compra en el valor ordinal `1` para todas las transacciones generadas hacia GETEC/SAP.
* **`Correlativo PEP 2 (001)`:** Valor parametrizado inicial (`001`) asignado como raíz del elemento PEP nivel 2 en la estructura WBS de imputación financiera de Más Despliegue.
* **`Firma de EECC (Habilitación / Exención de Firma de Contrata)`:** Condición operativa del subproyecto configurada en el Tab de Firmas mediante la opción `Permite Firma de Jefe EECC`. Si está inactiva, exime la participación de la Empresa Colaboradora en el circuito de certificación por necesidad imperiosa, permitiendo que la validación y firma del acta sea asumida directamente por el personal de supervisión y jefatura de Integratel/TDP. *(Diferenciada de `Sin Contrata`, que aplica a obras creadas sin vinculación contractual a una EECC).*
* **`Sin Contrata`:** Modalidad operativa para subproyectos y obras que se gestionan internamente sin requerir la asignación ni contrato marco de una empresa colaboradora.
* **`Estaciones Técnicas Móviles`:** Catálogo selecto y reducido de estaciones de red asignables a un subproyecto móvil en Más Despliegue, caracterizado por no contar con la figura de "Estación Ancla" (a diferencia de los esquemas de Planta Externa de Fija).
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
| `MSG-MAS-009` | Error | `La descripción de la obra no debe contener espacios en los extremos ni caracteres especiales no permitidos.` | `RN-MAS-009` | Normalización y sanitización de texto en Registro Obra |
| `MSG-MAS-010` | Error | `Debe completar la totalidad de campos obligatorios requeridos para la modalidad de presupuesto seleccionada (OPEX o CAPEX).` | `RN-MAS-010` | Validación presupuestaria excluyente en Registro Obra |
| `MSG-MAS-011` | Error | `Debe seleccionar un Ítem Plan Grupal válido y activo al marcar la opción de OC Grupal.` | `RN-MAS-011` | Asociación a Itemplan Madre en Registro Obra |
| `MSG-MAS-012` | Error | `El código de sitio ingresado no existe en Site Inventory o no responde el servicio HTTP de validación.` | `RN-MAS-012` | Validación de Código Sitio en Subproyecto Móvil |
| `MSG-MAS-013` | Info | `El subproyecto opera bajo modalidad OC Bolsa; los ítems hijos consumirán el presupuesto del Itemplan bolsa.` | `RN-MAS-013` | Configuración y creación de OC Bolsa Móvil |
| `MSG-MAS-014` | Error | `Se ha alcanzado el cupo máximo planificado para la fase activa. No es posible crear nuevos Itemplans en este subproyecto.` | `RN-MAS-014` | Control de capacidad anual por fase activa |
| `MSG-MAS-015` | Info | `Subproyecto configurado con exención de firma de EECC por necesidad imperiosa; la certificación iniciará en Nivel Supervisor TDP.` | `RN-MAS-015` | Configuración y flujo de firmas digitales |
| `MSG-MAS-016` | Info | `Se ha aplicado la posición fija 1 (PO = 1) para las órdenes de compra asociadas a este subproyecto móvil.` | `RN-MAS-016` | Emisión y parametrización de OC en SAP |
| `MSG-MAS-017` | Info | `Correlativo PEP 2 inicializado en valor base 001 para la estructura presupuestal WBS.` | `RN-MAS-017` | Parametrización contable PEP 2 del subproyecto |
| `MSG-MAS-018` | Info | `No se encontraron subproyectos móviles que coincidan con el criterio de búsqueda ingresado.` | `RN-MAS-001` | Bandeja DataTable Móvil |
| `MSG-MAS-019` | Error | `Error al exportar los datos al formato seleccionado. Por favor, reintente en unos momentos.` | `RN-GLO-006` | Exportación multiformato |
| `MSG-MAS-020` | Error | `Acceso denegado: Su usuario no cuenta con privilegios administrativos para visualizar el tab Móvil.` | `RN-GLO-002` | Control de acceso RBAC |
| `MSG-MAS-021` | Error | `El Itemplan ya cuenta con una PO de Mano de Obra activa. No se permite registrar más de una PO activa por obra.` | `RN-MAS-018` | Creación de PO en Registro PO Móvil |
| `MSG-MAS-022` | Error | `El archivo no contiene partidas válidas asociadas al contrato marco y contrata del Itemplan, o las cantidades ingresadas no son válidas.` | `RN-MAS-019` | Carga y procesamiento de partidas |
| `MSG-MAS-023` | Info | `PO creada exitosamente. El Itemplan Bolsa asociado ha transicionado al estado EN APROBACIÓN.` | `RN-MAS-020` | Creación de PO de Itemplan Hijo en OC Bolsa |
| `MSG-MAS-025` | Error | `No se puede validar la cotización: El proveedor asignado no cuenta con un Contrato Marco activo o vigente.` | `RN-MAS-022` | Validación de cotización (Contrato Marco) |
| `MSG-MAS-026` | Error | `El monto total de la cotización es inferior al umbral mínimo requerido para la emisión de Orden de Compra (S/ 30.00).` | `RN-MAS-022` | Validación de cotización (Costo Mínimo) |
| `MSG-MAS-027` | Error | `Disponibilidad presupuestal insuficiente en la bolsa o elemento PEP asignado para autorizar la cotización. Caso derivado a quiebre presupuestal.` | `RN-MAS-022` | Validación de cotización (Control Presupuestal) |
| `MSG-MAS-028` | Info | `La cotización ha sido aprobada bajo modalidad OC Bolsa / Itemplan Hijo. Se asignó la OC de la bolsa y la obra transicionó directamente a EN OBRA.` | `RN-MAS-021` | Validación Fast-Track OC Bolsa / Itemplan Hijo |
| `MSG-MAS-029` | Info | `La cotización ha sido rechazada exitosamente. El Itemplan retornó al estado REGISTRADO para subsanación de la EECC.` | `RN-MAS-002` | Rechazo de cotización por Gestor Integratel |
| `MSG-MAS-030` | Error | `Inconsistencia en Costo SAP: La diferencia absoluta con el costo web supera la tolerancia máxima permitida de 1.00 para moneda nacional.` | `RN-MAS-023` | Carga masiva de OC (Tolerancia de costo) |
| `MSG-MAS-031` | Error | `La Orden de Compra {oc} ya se encuentra asignada a otro Itemplan en el sistema o la solicitud no está pendiente.` | `RN-MAS-024` | Carga masiva de OC (Unicidad y estado) |
| `MSG-MAS-032` | Error | `El costo final de la PO de Mano de Obra debe ser estrictamente mayor a cero.` | `RN-MAS-025` | Liquidación de PO MO (Costo mínimo final) |
| `MSG-MAS-033` | Error | `Debe aprobar la totalidad de las POs de equipo asociadas a la obra OPEX para proceder con la liquidación.` | `RN-MAS-026` | Liquidación de obra OPEX (POs de equipos) |
| `MSG-MAS-034` | Error | `El archivo de evidencia excede el tamaño máximo permitido (10 MB) o no corresponde a una extensión autorizada (.pdf, .doc, .xlsx, .ppt, .zip).` | `RN-MAS-026` | Carga de evidencias de liquidación |
| `MSG-MAS-035` | Error | `Debe descargar y revisar las evidencias documentales y fotográficas antes de proceder con la validación de la obra.` | `RN-MAS-027` | Bandeja de validación de obra |
| `MSG-MAS-036` | Error | `La obra no puede ser validada debido a que presenta solicitudes de edición de OC pendientes de aprobación.` | `RN-MAS-027` | Bandeja de validación de obra |
| `MSG-MAS-037` | Error | `Saldo presupuestal insuficiente en PEP1 SAP para autorizar la adenda de edición CAPEX. La obra ha sido enviada a la bandeja de quiebres.` | `RN-MAS-028` | Aprobación de validación CAPEX |
| `MSG-MAS-038` | Error | `El incremento de costo de la PO supera el umbral permitido. La solicitud ha sido derivada a quiebre de edición.` | `RN-MAS-029` | Control de incremento porcentual |

### 4.2 Mensajes de Confirmación (`MSG-MAS-CNF`)
| Código | Tipo | Texto Oficial del Mensaje | Contexto Operativo |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-CNF-001` | Confirmación | `¿Está seguro de que desea registrar la obra para el proyecto {proyecto} y sitio {codigo_sitio}?` | Modal previo al guardado formal del Itemplan |
| `MSG-MAS-CNF-002` | Confirmación | `¿Está seguro de que desea generar la PO de Mano de Obra para el Itemplan {itemplan} por un monto total de S/ {monto_total}?` | Modal de confirmación al presionar Crear PO |
| `MSG-MAS-CNF-003` | Confirmación | `¿Está seguro de que desea {accion} la cotización de la obra {itemplan} por un importe total de S/ {importe}?` | Modal de confirmación en Validación de Cotización |
| `MSG-MAS-CNF-004` | Confirmación | `¿Está seguro de que desea asignar la Orden de Compra a las {total_obras} obras válidas procesadas?` | Modal previo al procesamiento en Asignar OC |
| `MSG-MAS-CNF-005` | Confirmación | `¿Está seguro de proceder con la actualización y liquidación de la PO de Mano de Obra? Asegúrese de que la información ingresada sea la correcta.` | Modal previo a liquidar PO MO |
| `MSG-MAS-CNF-006` | Confirmación | `¿Está seguro de registrar las evidencias técnicas y fotográficas? Esta acción fijará el avance de la obra al 100%.` | Modal previo a guardar evidencias |
| `MSG-MAS-CNF-007` | Confirmación | `¿Está seguro de realizar esta acción? Al aceptar, se validará y se dará por terminada la obra.` | Modal de aprobación en Bandeja Validación |
| `MSG-MAS-CNF-008` | Confirmación | `¿Está seguro de rechazar la liquidación de la obra? El Itemplan retornará al estado EN OBRA para subsanación por la contrata.` | Modal de rechazo en Bandeja Validación |

### 4.3 Mensajes de Éxito (`MSG-MAS-SUC`)
| Código | Tipo | Texto Oficial del Mensaje | Contexto Operativo |
| :--- | :---: | :--- | :--- |
| `MSG-MAS-SUC-001` | Éxito | `La obra ha sido registrada exitosamente con el código correlativo {codigo_obra} en estado REGISTRADO.` | Confirmación de persistencia y asignación de correlativo |
| `MSG-MAS-SUC-002` | Éxito | `Se ha generado exitosamente la PO {codigo_po} para el Itemplan {itemplan}. La obra pasa al estado EN APROBACIÓN.` | Confirmación de generación de PO de cotización |
| `MSG-MAS-SUC-003` | Éxito | `La cotización del Itemplan {itemplan} ha sido validada exitosamente. La obra transiciona al estado {nuevo_estado}.` | Confirmación de validación de cotización |
| `MSG-MAS-SUC-004` | Éxito | `Se asignaron exitosamente las Órdenes de Compra a {total_atendidas} obras. Las solicitudes han pasado a estado ATENDIDO y las obras a EN OBRA.` | Confirmación de atención masiva de OC por GETEC |
| `MSG-MAS-SUC-005` | Éxito | `Liquidación de obra registrada exitosamente. El Itemplan {itemplan} pasa al estado PRE-LIQUIDADO con avance al 100%.` | Confirmación de liquidación completa por EECC |
| `MSG-MAS-SUC-006` | Éxito | `La obra {itemplan} ha sido validada exitosamente. El Itemplan transiciona al estado {nuevo_estado} y se han generado las solicitudes correspondientes.` | Confirmación de validación de obra por Gestor |






