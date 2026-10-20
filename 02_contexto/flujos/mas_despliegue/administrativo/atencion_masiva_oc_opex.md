---
flow_id: "FLUJO-MAS-ADM-OC-MAS-OPEX"
name: "Flujo Administrativo: Hub de Atención Masiva de Orden de Compra OPEX"
domain: "mas_despliegue"
subdomain: "administrativo"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-134"
  child_stories:
    - "HU-MAS-ADM-021"
    - "HU-MAS-ADM-022"
    - "HU-MAS-ADM-023"
    - "HU-MAS-ADM-024"
    - "HU-MAS-ADM-025"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "upMasiOcMenOpex"
  permission_db_id: 328
  controller: "controllers/cf_certificacion/C_registro_oc_solicitud_masivo_menu_opex.php"
  view: "views/vf_certificacion/v_registro_oc_solicitud_masivo_menu_opex.php"
  module_js: []
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-MAS-003"
  - "RN-MAS-006"
  - "RN-MAS-008"
  - "RN-MAS-010"
  - "RN-MAS-022"
  - "RN-MAS-024"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo Administrativo: Hub de Atención Masiva de Orden de Compra OPEX (`/upMasiOcMenOpex`)

> **Identificador:** `FLUJO-MAS-ADM-OC-MAS-OPEX`  
> **Propósito Operativo:** Consola centralizadora y hub de navegación para la selección y despacho de las modalidades de atención y actualización masiva de Órdenes de Compra financiadas bajo la modalidad de gasto operativo (OPEX) en Más Despliegue.  
> **Ruta Legacy de Acceso:** `/upMasiOcMenOpex` (Permiso DB: `328` - Atención Masiva de Orden Compra OPEX, Módulo Padre: `308` - Orden De Compra)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Administrativo / Certificación  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Gobernar el punto de entrada unificado y la distribución operativa para los procesos de conciliación, atención y actualización masiva de solicitudes de Orden de Compra (OC) bajo la modalidad presupuestaria de gasto operativo (**OPEX**) en Más Despliegue.

Este módulo opera como el menú distribuidor para el equipo de **GETEC (Gestión Económica / Finanzas)**, asegurando que el usuario autenticado acceda de forma controlada y segregada a las sub-consolas transaccionales de carga batch según sus privilegios en el árbol de permisos RBAC, sin intervención de robots RPA en el circuito de Más Despliegue:

1. **CREACIÓN MASIVA OPEX (`getAtencionMasivoOpex`):** Carga en lote de Cestas, Números de OC y Posiciones emitidas en SAP para solicitudes de Creación de OC OPEX en estado `PENDIENTE`, conciliando cuentas contables, centros de costo (CECO) y líneas OPEX, transitando las obras hacia el estado `EN OBRA`. Ver especificación detallada en [atencion_masiva_creacion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_opex.md).
2. **EDICIÓN MASIVA OPEX (`getEdicionMasivoOpex`):** Carga masiva de montos de Costo SAP conciliados para solicitudes de Edición de OC OPEX, actualizando el maestro de obra y liberando solicitudes de certificación en espera. Ver especificación detallada en [atencion_masiva_edicion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_opex.md).
3. **CERTIFICACIÓN MASIVA OPEX (`getCertificacionMasivoOpex`):** Ingesta en lote de Códigos Oficiales de Certificación contable para solicitudes OPEX con actas suscritas, transitando los Itemplans hacia el estado `CERTIFICADO`. Ver especificación detallada en [atencion_masiva_certificacion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_opex.md).
4. **TRANSICIÓN MASIVA DE ACTAS OPEX (`getRegCertiMasivoPdtOpex`):** Regularización en lote de solicitudes en espera de acta (`estado = 5`) hacia estado `PENDIENTE` (`estado = 1`) tras la suscripción completa de firmas digitales. *(Nota de Auditoría Legacy: En el sistema anterior este control requería una habilitación especial reservada al usuario `'hub lean soporte 2'`; en la arquitectura target se desacopla como una capacidad administrativa gobernada formalmente mediante scopes y roles RBAC).* Ver especificación detallada en [atencion_masiva_transicion_actas_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_opex.md).

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Actividad Operativa / Fase | Analista GETEC (Finanzas) | Gestor Integratel (TDP) | HubLean (Sistema Orquestador) |
|---|:---:|:---:|:---:|
| **1. Acceso y Validación de Privilegios en Hub OPEX** | **A / R** | I | **S** (Valida Permiso DB ID 328) |
| **2. Selección y Enrutamiento a Sub-Consola OPEX** | **A / R** | I | **R** (Redirige a Sub-Consola) |
| **3. Carga y Procesamiento de Archivo Excel OPEX** | **A / R** | I | **R** (Valida Archivo y Persiste) |
| **4. Imputación a Presupuesto y Registro de Auditoría** | I | I | **R** (Genera Trazabilidad Delta) |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Validación de Seguridad"]
        start_node(["🟢 Inicio: Acceso a /upMasiOcMenOpex"]) --> check_auth{"❓ ¿Sesión Activa?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> check_permiso{"❓ ¿Cuenta con Permiso DB ID 328?"}
        check_permiso -- "No" --> redirect_denied["🔴 Bloquear Acceso / Redirigir"]
        check_permiso -- "Sí" --> check_special{"❓ ¿Cuenta con Privilegios Administrativos Especiales?"}
        check_special -- "Sí" --> load_menu_full["📋 Desplegar Consola con Selector Habilitado Completo"]
        check_special -- "No" --> load_menu_std["📋 Desplegar Consola con Opción de Actas Inhabilitada"]
    end

    subgraph S2 ["2. Selección y Decisión de Modalidad OPEX"]
        load_menu_full --> select_option["📝 Seleccionar Modalidad de Atención Masiva OPEX"]
        load_menu_std --> select_option
        select_option --> click_continue["👆 Clic en Botón 'IR A OPCION' (goToOption)"]
        click_continue --> validate_selection{"❓ ¿Opción Válida Seleccionada?"}
        validate_selection -- "No (Vacío)" --> alert_missing["⚠️ Alerta: Debe seleccionar una opción"]
        alert_missing --> select_option
        validate_selection -- "Sí" --> branch_route{"❓ ¿Ruta Destino Seleccionada?"}
    end

    subgraph S3 ["3. Despacho hacia Sub-Consolas de Carga Batch OPEX"]
        branch_route -- "getAtencionMasivoOpex" --> nav_creacion["🧭 Redirigir a /getAtencionMasivoOpex (Creación Masiva OPEX)"]
        branch_route -- "getEdicionMasivoOpex" --> nav_edicion["🧭 Redirigir a /getEdicionMasivoOpex (Edición Masiva OPEX)"]
        branch_route -- "getCertificacionMasivoOpex" --> nav_certificacion["🧭 Redirigir a /getCertificacionMasivoOpex (Certificación Masiva OPEX)"]
        branch_route -- "getRegCertiMasivoPdtOpex" --> nav_actas["🧭 Redirigir a /getRegCertiMasivoPdtOpex (Transición de Actas OPEX)"]
    end

    nav_creacion --> end_node(["🔴 Fin: Redirección Concluida a Sub-Consola OPEX"])
    nav_edicion --> end_node
    nav_certificacion --> end_node
    nav_actas --> end_node
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor GETEC as Analista GETEC (Finanzas)
    participant UI as Consola Hub OPEX (/upMasiOcMenOpex)
    participant Core as Backend HubLean (C_registro_oc_solicitud_masivo_menu_opex)
    participant LibUtils as Componente lib_utils (RBAC)
    participant SubConsola as Sub-Consola de Carga Batch OPEX Destino

    Note over GETEC,UI: Fase 1: Autenticación y Autorización
    GETEC->>UI: 1. Accede a la URL /upMasiOcMenOpex
    UI->>Core: 2. Petición GET /upMasiOcMenOpex
    Core->>Core: 3. Validar sesión activa (usernameSession, descPerfilSession)
    Core->>LibUtils: 4. getHTMLPermisos(permisos, 308, 328, ID_MODULO_ADMINISTRATIVO)
    LibUtils-->>Core: 5. Retorna hasPermiso = true y opciones HTML
    Core->>Core: 6. Evaluar habilitación administrativa para opción de actas
    Core-->>UI: 7. Renderiza vista v_registro_oc_solicitud_masivo_menu_opex con selector #selectOptionCho

    Note over GETEC,UI: Fase 2: Selección y Despacho Operativo
    GETEC->>UI: 8. Selecciona modalidad en dropdown (#selectOptionCho)
    GETEC->>UI: 9. Hace clic en botón "IR A OPCION"
    UI->>UI: 10. Ejecuta función goToOption()
    alt Opción Válida Seleccionada
        UI->>SubConsola: 11a. Redirección HTTP hacia la sub-consola seleccionada (/getAtencionMasivoOpex, etc.)
        SubConsola-->>GETEC: 12a. Despliega interfaz de carga de archivo Excel para la modalidad OPEX
    else Opción Vacía o Inhabilitada
        UI-->>GETEC: 11b. Muestra advertencia exigiendo selección válida
    end
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de Navegación del Hub
| Control UI | Identificador DOM / Name | Tipo Funcional | Opciones / Valores Admisibles | Comportamiento y Validación |
|---|---|---|---|---|
| **Selector de Modalidad OPEX** | `#selectOptionCho` | Select Dropdown (Select2) | • ` ` (Vacío / Seleccionar)<br>• `getAtencionMasivoOpex: CREACION`<br>• `getEdicionMasivoOpex: EDICION`<br>• `getCertificacionMasivoOpex: CERTIFICACION`<br>• `getRegCertiMasivoPdtOpex: PENDIENTE DE ACTA > PENDIENTE` (Habilitación Condicional) | Obligatorio para continuar. Almacena el valor de ruta de la sub-consola destino. La opción de actas se bloquea (`disabled`) si el usuario no posee privilegios administrativos superiores. |
| **Botón de Enrutamiento** | `<button class="btn btn-success">` | Botón Acción | Texto: "IR A OPCION" | Ejecuta la función JavaScript `goToOption()`. Obtiene el valor recortado con `$.trim($('#selectOptionCho').val())`. Si el valor es vacío, impide la redirección. Si es válido, redirige a `window.location.href = option`. |

### 3.2 Matriz de Opciones y Destinos de Sub-Consolas OPEX
| Clave de Opción | Texto Desplegado en UI | Módulo / Transacción Asignada | Ruta Destino | Flujo Detallado | Estructura Requerida de Archivo en Destino |
|---|---|---|---|---|---|
| `getAtencionMasivoOpex` | `CREACION` | Carga Masiva de Creación de OC OPEX | `/getAtencionMasivoOpex` | [atencion_masiva_creacion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_opex.md) | 4 columnas: `Cód. Solicitud`, `Cesta`, `Orden de Compra`, `Monto SAP`. Imputación contra CECO y Cuenta OPEX. |
| `getEdicionMasivoOpex` | `EDICION` | Carga Masiva de Edición de OC OPEX | `/getEdicionMasivoOpex` | [atencion_masiva_edicion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_opex.md) | 3 columnas: `Cód. Solicitud`, `Costo SAP`, `Comentario Justificativo`. Ajuste presupuestario de gasto operativo. |
| `getCertificacionMasivoOpex` | `CERTIFICACION` | Carga Masiva de Certificación de OC OPEX | `/getCertificacionMasivoOpex` | [atencion_masiva_certificacion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_opex.md) | 2 columnas: `Cód. Solicitud`, `Código de Certificación`. Requiere actas con 100% de firmas suscritas. |
| `getRegCertiMasivoPdtOpex` | `PENDIENTE DE ACTA > PENDIENTE` | Regularización Masiva de Actas OPEX | `/getRegCertiMasivoPdtOpex` | [atencion_masiva_transicion_actas_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_opex.md) | 1 columna: `Cód. Solicitud`. Transiciona solicitudes en espera de acta (`estado = 5`) hacia `PENDIENTE` (`estado = 1`). |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Expiración de sesión de usuario autenticado | `MSG-MAS-ATM-001` | `$logedUser == null` / `redirect('login')` | SEGURIDAD / RBAC | Redirección inmediata a pantalla de autenticación | "Su sesión ha expirado. Ingrese nuevamente al sistema." |
| Usuario sin permiso DB ID 328 asignado | `MSG-MAS-ATM-002` | `$result['hasPermiso'] == false` | SEGURIDAD / RBAC | Bloqueo de acceso y redirección a página de inicio | "Acceso denegado: no cuenta con privilegios para Atención Masiva de OC OPEX." |
| Clic en "IR A OPCION" sin seleccionar modalidad | `MSG-MAS-ATM-003` | `goToOption(): option == ""` | ANALISTA GETEC | Bloqueo de avance en cliente | "Debe seleccionar una opción para continuar." |
| Opción seleccionada inexistente o fuera de catálogo | `MSG-MAS-ATM-004` | `goToOption(): option != catalogo` | SOPORTE HUBLEAN | Interrupción y notificación de error | "Opción seleccionada no válida." |
| Intento de acceso a opción de actas sin privilegios | `MSG-MAS-ATM-006` | `option == "" && disabled` | SEGURIDAD / RBAC | Bloqueo del control de interfaz | "La funcionalidad de regularización de actas pendientes está restringida a perfiles de soporte autorizado." |
| Estructura de archivo corrupta o incompleta en destino | `MSG-MAS-ATM-005` | Excepción de parser en sub-consola destino | ANALISTA GETEC | Rechazo del lote por la sub-consola | "El archivo cargado no cumple con la estructura requerida para la modalidad OPEX seleccionada." |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-003` (Datos Mandatorios para Atención de Creación de OC por GETEC):** Toda carga batch de creación ejecutada desde las consolas hijas debe contener estrictamente los cuatro atributos de conciliación contable: `Cód. Solicitud` (formato `YYYY-MM-XXXXX`), `Cesta`, `Orden de Compra` y `Monto SAP`.
* **`RN-MAS-006` (Disparo Condicional de Solicitud de Edición de OC):** Las cargas masivas de edición (`getEdicionMasivoOpex`) actualizan el monto liquidado y validan que el costo imputado concilie con el balance financiero del gasto operativo de la obra.
* **`RN-MAS-008` (Sincronización de Edición y Firmas para Habilitar Certificación):** Las solicitudes certificadas en lote (`getCertificacionMasivoOpex`) deben verificar previamente que el 100% de los firmantes jerárquicos hayan suscrito el Acta de Certificación (`idEstadoFirma = 5`).
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):** La atención masiva bajo este flujo rige de forma exclusiva para solicitudes catalogadas bajo gasto operativo (**OPEX**), validando la imputación de Centros de Costo (CECO), Cuentas Contables y Áreas Funcionales, e inhibiendo el uso de elementos PEP de inversión propios de CAPEX.
* **`RN-MAS-022` (Disponibilidad Presupuestal OPEX):** Valida la disponibilidad de saldo presupuestal proyectado en la bolsa financiera asociada a la combinación de Subproyecto, Fase, EECC y CECO/Cuenta contable antes de comprometer la atención de la orden.
* **`RN-MAS-024` (Consistencia Contable OPEX y Unicidad de OC):** El número de Orden de Compra asignado debe ser unívoco en el sistema (sin colisión presupuestal), la solicitud debe encontrarse en estado `PENDIENTE` y no registrar quiebres presupuestales activos.
* **`RN-GLO-001` (Secuencia Obligatoria de Estados del Itemplan):** La atención de creación transita las obras de `PDT. OC` a `EN OBRA`; la certificación transita de `EN CERTIFICACIÓN` a `CERTIFICADO`. No se permite el salto arbitrario de estados.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):** Toda navegación, selección y despacho transaccional exige token JWT vigente y pertenencia a los roles y scopes de gestión económica de Más Despliegue.

---

## 6. Desglose Operacional y Desacoplamiento (Base para Jira)

### 6.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 1: Autenticación RBAC y Carga de Menú Dinámico OPEX
* **Propósito Operativo:** Validar la identidad del usuario y verificar que cuente con el permiso de Atención Masiva OPEX (ID `328`, Módulo `308`), desplegando la consola de navegación correspondiente.
* **Criterios de Entrada:** Credenciales de sesión activa, árbol de permisos de transporte (`permisosArbolTransporte`).
* **Lógica de Decisión y Reglas de Negocio:** Evaluar si `usernameSession` no es nulo. Invocar `lib_utils::getHTMLPermisos(permisos, 308, 328, ID_MODULO_ADMINISTRATIVO)`. Si `hasPermiso == true`, cargar la vista; caso contrario, redirigir a login (`MSG-MAS-ATM-002`). Evaluar los privilegios para habilitar o inhabilitar la opción de regularización de actas pendientes.
* **Resultado y Efecto de Negocio:** Despliegue de la consola web con el selector `#selectOptionCho`.
* 📌 *Traza Legacy de Verificación:* Endpoint `/upMasiOcMenOpex` -> `C_registro_oc_solicitud_masivo_menu_opex::index()`.

#### Capacidad 2: Selección y Despacho Operativo de Modalidades Batch OPEX
* **Propósito Operativo:** Permitir al analista de GETEC seleccionar la modalidad de atención masiva OPEX que desea operar y despacharlo a la sub-consola especializada.
* **Criterios de Entrada:** Valor seleccionado en `#selectOptionCho`.
* **Lógica de Decisión y Reglas de Negocio:** Validar que el valor no sea vacío (`MSG-MAS-ATM-003`). Validar que pertenezca al catálogo cerrado de opciones autorizadas (`getAtencionMasivoOpex`, `getEdicionMasivoOpex`, `getCertificacionMasivoOpex`, `getRegCertiMasivoPdtOpex`). Ejecutar redirección hacia la URL correspondiente.
* **Resultado y Efecto de Negocio:** Apertura de la interfaz especializada para la carga del archivo Excel respectivo.
* 📌 *Traza Legacy de Verificación:* Función JavaScript `goToOption()` en `v_registro_oc_solicitud_masivo_menu_opex.php`.

#### Capacidad 3: Enrutamiento hacia Carga Masiva de Creación OC OPEX
* **Propósito Operativo:** Despachar al usuario hacia `/getAtencionMasivoOpex` para la importación en lote de órdenes de compra iniciales bajo gasto operativo (`PDT_OC` a `EN OBRA`).
* **Criterios de Entrada:** Selección de `getAtencionMasivoOpex`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de creación masiva OPEX (`RN-MAS-003`, `RN-MAS-010`).
* **Resultado y Efecto de Negocio:** Acceso habilitado a la sub-consola de importación de Cestas y OCs OPEX.
* 📌 *Traza Legacy:* Ruta `/getAtencionMasivoOpex` (`cf_certificacion/C_atencion_solicitud_oc_masivo_opex`).

#### Capacidad 4: Enrutamiento hacia Carga Masiva de Edición OC OPEX
* **Propósito Operativo:** Despachar al usuario hacia `/getEdicionMasivoOpex` para la actualización en lote de montos conciliados de Costo SAP en proyectos de gasto operativo (`RN-MAS-006`).
* **Criterios de Entrada:** Selección de `getEdicionMasivoOpex`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de adendas de edición OPEX.
* **Resultado y Efecto de Negocio:** Acceso habilitado a la sub-consola de edición masiva OPEX.
* 📌 *Traza Legacy:* Ruta `/getEdicionMasivoOpex` (`cf_certificacion/C_edicion_solicitud_oc_masivo_opex`).

#### Capacidad 5: Enrutamiento hacia Carga Masiva de Certificación OC OPEX
* **Propósito Operativo:** Despachar al usuario hacia `/getCertificacionMasivoOpex` para el registro masivo de códigos de certificación contable en obras OPEX con actas suscritas (`RN-MAS-008`).
* **Criterios de Entrada:** Selección de `getCertificacionMasivoOpex`.
* **Lógica de Decisión:** Enrutamiento a la sub-consola de certificación masiva OPEX.
* **Resultado y Efecto de Negocio:** Acceso habilitado a la sub-consola de certificación OPEX.
* 📌 *Traza Legacy:* Ruta `/getCertificacionMasivoOpex` (`cf_certificacion/C_certificacion_solicitud_oc_masivo_opex`).

#### Capacidad 6: Gobierno de Transición de Actas Pendientes y Desacoplamiento de Habilitación Especial
* **Propósito Operativo:** Proveer una compuerta administrativa segura para regularizar en lote solicitudes OPEX en espera de acta (`estado = 5`) hacia estado `PENDIENTE` (`estado = 1`), erradicando la deuda técnica de usuarios hardcodeados.
* **Criterios de Entrada:** Posesión del scope administrativo `SCOPE_ADMIN_OC_ACTAS` o rol de Soporte Nivel 2.
* **Lógica de Decisión:** En la arquitectura target, se elimina la comprobación fija por nombre de usuario (`strtoupper($username) == 'HUB LEAN SOPORTE 2'`) y se reemplaza por verificación formal de claims en el token JWT. Si cuenta con el privilegio, habilita el control; de lo contrario, permanece deshabilitado (`MSG-MAS-ATM-006`).
* **Resultado y Efecto de Negocio:** Disponibilidad controlada de la ruta de regularización de actas pendientes sin comprometer la seguridad ni requerir cuentas privilegiadas estáticas.
* 📌 *Traza Legacy:* `$habilitacionEspecial` en `C_registro_oc_solicitud_masivo_menu_opex.php` / Ruta `getRegCertiMasivoPdtOpex`.

### 6.2 Impacto en Procesos Consumidores (Downstream Referencial)
Este hub actúa como compuerta previa y orquestador de navegación hacia los motores de ingesta batch de gasto operativo en Más Despliegue:
1. **Sub-Consola de Creación OPEX (`/getAtencionMasivoOpex`):** Procesa archivos de 4 columnas, valida que no existan discrepancias entre Costo Web y Costo SAP, imputa el gasto a la bolsa OPEX correspondiente, transita solicitudes a `ATENDIDO` y cambia el estado del Itemplan de `PDT_OC` a `EN OBRA`. Ver [atencion_masiva_creacion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_creacion_oc_opex.md).
2. **Sub-Consola de Edición OPEX (`/getEdicionMasivoOpex`):** Actualiza el costo SAP imputado a centros de costo operativos y libera solicitudes de certificación en espera. Ver [atencion_masiva_edicion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_edicion_oc_opex.md).
3. **Sub-Consola de Certificación OPEX (`/getCertificacionMasivoOpex`):** Persiste el código oficial de certificación contable y transita el Itemplan a `CERTIFICADO`. Ver [atencion_masiva_certificacion_oc_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_certificacion_oc_opex.md).
4. **Sub-Consola de Transición de Actas OPEX (`/getRegCertiMasivoPdtOpex`):** Regulariza solicitudes de espera de acta (`estado = 5`) hacia `PENDIENTE` (`estado = 1`). Ver [atencion_masiva_transicion_actas_opex.md](file:///c:/Users/Fernando/PhpstormProjects/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/atencion_masiva_transicion_actas_opex.md).
5. **Sincronización SAP ERP MM/FI:** Los archivos procesados a través de estas sub-consolas provienen directamente de los reportes de exportación de pedidos y hojas de entrada de servicio (HES) en SAP ERP.

### 6.3 Criterios de Aceptación para Historias de Usuario (INVEST / BDD)

* **Escenario 1: Acceso Conforme al Hub de Atención Masiva OPEX (Happy Path):**
  * **Dado que** un analista de GETEC cuenta con sesión activa y permiso RBAC `328`,
  * **Cuando** accede a `/upMasiOcMenOpex`,
  * **Entonces** el sistema valida satisfactoriamente los privilegios y despliega la consola con el selector `#selectOptionCho` conteniendo las modalidades de Creación, Edición y Certificación OPEX.

* **Escenario 2: Despacho Exitoso hacia Sub-Consola de Creación Masiva OPEX:**
  * **Dado que** el analista se encuentra en la consola `/upMasiOcMenOpex`,
  * **Cuando** selecciona la opción `getAtencionMasivoOpex: CREACION` y pulsa "IR A OPCION",
  * **Entonces** el sistema ejecuta `goToOption()` y redirige de inmediato a la sub-consola `/getAtencionMasivoOpex`.

* **Escenario 3: Despacho Exitoso hacia Certificación Masiva OPEX:**
  * **Dado que** el analista se encuentra en la consola `/upMasiOcMenOpex`,
  * **Cuando** selecciona la opción `getCertificacionMasivoOpex: CERTIFICACION` y pulsa "IR A OPCION",
  * **Entonces** el sistema redirige a `/getCertificacionMasivoOpex` para procesar los códigos de certificación contable.

* **Escenario 4: Bloqueo de Avance por Omisión de Selección:**
  * **Dado que** el selector `#selectOptionCho` se encuentra en blanco (opción vacía),
  * **Cuando** el usuario hace clic en el botón "IR A OPCION",
  * **Entonces** el sistema detiene el avance y muestra la alerta `"Debe seleccionar una opción para continuar."` (`MSG-MAS-ATM-003`).

* **Escenario 5: Bloqueo de Acceso por Falta de Permiso 328:**
  * **Dado que** un usuario autenticado carece del permiso DB ID `328`,
  * **Cuando** intenta acceder directamente a `/upMasiOcMenOpex`,
  * **Entonces** el sistema deniega el acceso y lo redirige a la pantalla de login o inicio (`MSG-MAS-ATM-002`).

* **Escenario 6: Desacoplamiento de Habilitación Especial de Actas Pendientes:**
  * **Dado que** un usuario administrativo posee el scope RBAC `SCOPE_ADMIN_OC_ACTAS`,
  * **Cuando** accede a la consola `/upMasiOcMenOpex`,
  * **Entonces** el sistema habilita la opción de regularización de actas pendientes (`getRegCertiMasivoPdtOpex`), permitiendo su selección y despacho sin depender de usuarios hardcodeados.
