# Módulo Transversal: Usuarios y Roles RBAC (Shared Kernel)

> **Propósito:** Definir identidades, roles, permisos RBAC y scopes OAuth2/JWT compartidos por todos los dominios y microservicios en AWS.  
> **Fuente Oficial:** `insumos/Participants.xml` y Manuales Operativos de Fija, Más Despliegue y Sites Inventory.

---

## 1. Catálogo Oficial de Actores y Swimlanes (SSOT)

| Actor / Swimlane | ID en Participants.xml | Descripción Operativa | Ámbito de Acción |
| :--- | :--- | :--- | :--- |
| **`Integratel`** | `ce9eb8eb-0863-4695-a680-e7f28238797a` | Usuario gestor de Integratel responsable del registro de obras, validación de cotizaciones y terminación de liquidación. | Fija, Más Despliegue, Sites |
| **`Empresa Colaboradora (EECC)`** | `ca1475f0-34f5-4131-8fb8-33abc1b903b7` | Contratista externa encargada de cotizar partidas de baremo, tramitar licencias, ejecutar obra en campo y liquidar POs. | Fija, Más Despliegue, Sites (Torrero) |
| **`HubLean`** | `750e708d-0aa8-4ee3-b0a0-a4e833b2cab8` | Sistema orquestador Docs-as-Code de transiciones de estado, cálculo de baremos y generación de solicitudes de OC/certificación. | Transversal |
| **`GETEC`** | `cae89afb-ddfd-4b53-bf54-d6fc77799ce0` | Usuario de Gestión Económica responsable de la atención de OCs, adendas y certificaciones contables en SAP ERP. | Transversal |
| **`Firmantes`** | `99ff553c-2289-45ce-adea-cf4f2cf47198` | Representantes autorizados de Integratel y EECC encargados de suscribir el Acta de Certificación en orden jerárquico estricto. | Transversal |
| **`RPA`** | `975c5d99-b6cd-4f2b-b8f4-b23bd1474af2` | Procesos de automatización robótica para interfaz y carga masiva de datos entre HubLean, GETEC y SAP. | Transversal |

---

## 2. Roles y Matriz RBAC por Dominio

### 2.1 Dominio Fija y Más Despliegue
* `ROLE_GESTOR_INTEGRATEL`: Alta de Itemplan, validación de cotizaciones y aprobación de liquidación en `Bandeja Validación`.
* `ROLE_EECC`: Cotización de partidas, gestión de Vale de Reserva (VR) y liquidación de POs con evidencias fotográficas.
* `ROLE_GETEC`: Atención masiva de creación, edición y certificación de Órdenes de Compra.
* `ROLE_FIRMANTE_N1_EECC`: Suscripción digital como Jefe de EECC.
* `ROLE_FIRMANTE_N2_SUPERVISOR`: Suscripción digital como Supervisor de Integratel.
* `ROLE_FIRMANTE_N3_JEFE_TDP`: Suscripción digital como Jefe de TDP.
* `ROLE_FIRMANTE_N4_GERENTE_TDP`: Suscripción digital como Gerente de TDP (Cierre de Acta).

### 2.2 Dominio Sites Inventory (`site`)
* `ROLE_GESTOR_SOLICITANTE`: Creación de requerimientos de baja (`BAJA-NR-…` / `BAJA-R-…`) y carga de sustento obligatorio.
* `ROLE_GESTOR_REUBICADOR`: Evaluación de solicitudes de reubicación y designación del Comité de Revisión.
* `ROLE_GESTOR_DESMONTAJE`: Atención del requerimiento de baja NR y registro de la `Fecha de Baja de Sitio`.
* `ROLE_COMITE_EVALUADOR`: Integrantes de Planning, Transporte, Desempeño, Calidad, Regulatorio, Contratos y Operaciones.
* `ROLE_TORRERO`: Carga de TSS/FVT, anteproyecto, licencias FUIT/D.J., LPE y reportes de energía en B&S.
* `ROLE_GESTOR_TDP`: Validación de anteproyecto, LPE, Carta de Inicio y registro mandatorio de Fecha `P.E.S.`.
* `ROLE_CONSULTOR_BAJA`: Consulta y exportación de reportes históricos en Excel.

---

## 3. Catálogo de Scopes OAuth2 / JWT

| Dominio | Scope OAuth2 | Descripción del Permiso |
| :--- | :--- | :--- |
| **Transversal** | `usuarios:profile:read` | Lectura de identidad y permisos del usuario |
| **Fija** | `fija:itemplan:create` | Creación de nuevos Itemplans en Plan Obra 2.0 |
| **Fija** | `fija:cotizacion:validate` | Aprobación o rechazo de cotización económica |
| **Fija** | `fija:liquidacion:terminate` | Dictamen de Terminación de Obra en Bandeja Validación |
| **Fija** | `fija:firmas:sign` | Firma electrónica del Acta de Certificación |
| **Más Despliegue** | `despliegue:lote:manage` | Orquestación masiva de campañas y lotes |
| **Sites** | `site:baja:create` | Registro de solicitud de baja NR / R |
| **Sites** | `site:baja:evaluate` | Veredicto de Comité Evaluador / Revisión |
| **Sites** | `site:baja:desmontaje` | Registro de Fecha de Baja y cierre de desmontaje |
| **Sites** | `site:bys:assign` | Asignación de Torrero y Código de Seguimiento |
| **Sites** | `site:bys:pes` | Aprobación de Carta de Inicio y Fecha P.E.S. |

---

## 4. Gobernanza y Seguridad
* Todos los endpoints de los microservicios (`ms-sitios-inventory`, `ms-fija-core`, `ms-despliegue-orchestrator`) deben validar obligatoriamente la presencia de los roles y scopes anteriores en el token JWT (`Authorization: Bearer <token>`).
