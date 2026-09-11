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

## 4. Glosario Exhaustivo de Conceptos de Usuario e Identidad

### 4.1 `Username` (Identificador de Login)
* **Definición:** Cadena alfanumérica única en minúsculas, sin espacios ni caracteres especiales, asignada a cada persona física o cuenta de servicio para autenticarse en el sistema.
* **Formato:** Sanitizado en minúsculas (ej: `calvarado`, `jlopez_cobra`). Longitud entre 4 y 30 caracteres.

### 4.2 `Perfil Fija` vs. `Perfil Más Despliegue`
* **Perfil Fija:** Conjunto de privilegios, roles y permisos de interfaz específicos para la gestión, planificación, diseño, liquidación y certificación de obras de telecomunicaciones de red fija (planta externa, planta interna, rutas ópticas, accesos, etc.).
* **Perfil Más Despliegue:** Conjunto de privilegios y permisos orientados al despliegue masivo móvil, transporte de fibra óptica (FO), adecuaciones y campañas de red móvil celular.
* **Coexistencia:** Un usuario puede tener asignados simultáneamente uno o múltiples perfiles de Fija y Más Despliegue según sus atribuciones operativas.

### 4.3 `Nivel de Validación Presupuestal`
* **Definición:** Escalamiento jerárquico de control de gasto que define la capacidad de un usuario gestor para evaluar, dictaminar o autorizar variaciones y compromisos presupuestales en obras de red fija.
* **Valores Cerrados:**
  * `Ninguno`: Usuario sin atribuciones de aprobación presupuestal (solo consulta o ejecución operativa).
  * `Nivel 1`: Revisión y validación inicial de partidas, cotizaciones y cupos presupuestales.
  * `Nivel 2`: Aprobación final y dictamen vinculante de autorización de gasto / sobrecostos.

### 4.4 `Jefatura Territorial`
* **Definición:** División geográfica y operativa del territorio nacional peruano para la administración, supervisión y ejecución de obras de telecomunicaciones.
* **Catálogo Oficial de 17 Jefaturas Territoriales:**
  1. `Arequipa`
  2. `Ayacucho`
  3. `Cajamarca`
  4. `Chiclayo`
  5. `Chimbote`
  6. `Cusco`
  7. `Huancayo`
  8. `Ica`
  9. `Iquitos`
  10. `Piura`
  11. `Puno`
  12. `Tacna`
  13. `Trujillo`
  14. `Lima Centro`
  15. `Lima Este`
  16. `Lima Norte`
  17. `Lima Sur`

### 4.5 `Rol de Firma Digital`
* **Definición:** Designación institucional que habilita al usuario a visar y rubricar electrónicamente las Actas de Certificación de obra en estricto cumplimiento de la jerarquía secuencial de firmas.
* **Catálogo de 4 Roles Institucionales:**
  * `Rol 1 (Gerente)`: Gerente de Telefónica del Perú (TDP). Emite la firma final de cierre financiero del acta.
  * `Rol 2 (Jefe TDP)`: Jefe de Área de Telefónica del Perú. Realiza la aprobación técnica institucional.
  * `Rol 3 (Jefe EECC)`: Representante / Jefe de la Empresa Colaboradora (Contrata). Emite la primera firma de conformidad de obra ejecutada.
  * `Rol 4 (Supervisor)`: Supervisor de Calidad / Obras de Integratel. Realiza la verificación y visto bueno técnico en campo.

### 4.6 `EECC Unitaria` (Principio de Empresa Colaboradora Única)
* **Definición:** Regla de integridad estructural que establece que toda cuenta de usuario debe pertenecer a una sola Empresa Colaboradora (o TDP interno) a la vez. Aunque el usuario posea múltiples perfiles o proyectos asignados, todas sus acciones contractuales se imputan exclusivamente a dicha contrata.

### 4.7 `Firma Gráfica Estampada`
* **Definición:** Imagen rasterizada digitalizada (PNG/JPG) con la rúbrica formal del usuario, almacenada de forma segura en repositorios cloud protegidos, que se inserta y estampa dinámicamente en los reportes PDF de Actas de Certificación al momento de emitir la firma electrónica.

---

## 5. Gobernanza y Seguridad
* Todos los endpoints de los microservicios (`ms-usuarios-iam`, `ms-sitios-inventory`, `ms-fija-core`, `ms-despliegue-orchestrator`) deben validar obligatoriamente la presencia de los roles y scopes anteriores en el token JWT (`Authorization: Bearer <token>`).

---

## 6. Referencia a Catálogos Específicos por Dominio

Los perfiles operativos, permisos granulares y rutas de interfaz específicas de cada línea de negocio se encuentran documentados exclusivamente dentro de sus respectivos glosarios y contextos de dominio:
* **Dominio Fija:** [`01_glosario/dominios/fija.md#4-catálogo-oficial-de-perfiles-operativos-del-dominio-fija-glosario-ssot`](fija.md#4-catálogo-oficial-de-perfiles-operativos-del-dominio-fija-glosario-ssot) y [`02_contexto/fija/permisos_perfiles/catalogo_perfiles_y_capacidades.md`](../../02_contexto/fija/permisos_perfiles/catalogo_perfiles_y_capacidades.md)
* **Dominio Más Despliegue:** [`01_glosario/dominios/mas_despliegue.md`](mas_despliegue.md)
* **Dominio Sites Inventory:** [`01_glosario/dominios/sites_inventory.md`](sites_inventory.md)



