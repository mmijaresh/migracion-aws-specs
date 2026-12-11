---
flow_id: "FL-FIJ-SUB-033-04-BANDERA-ROBOT-TRAMAS"
name: "Sub-Flujo de Conmutación de Bandera Robot RPA e Inspección de Tramas de Integración"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 182
permission_parent_id: 230
module_id: 2
route: "/cambiarFlgRobotCoti"
legacy_controller: "cf_cotizacion/C_bandeja_cotizacion_individual"
legacy_view: "vf_cotizacion/v_bandeja_cotizacion_individual"
legacy_model: "mf_cotizacion/m_bandeja_cotizacion_individual"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/bandeja_cotizacion_pin_sisego.md"
child_stories:
  - "HU-FIJ-033-04"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
  - "BOT RPA DE COTIZACIÓN AUTOMÁTICA"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-020"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion", "carga_masiva", "robot"]
legacy_trace:
  route: "/cambiarFlgRobotCoti"
  controller: "C_carga_archivo_robot"
  method: "cambiarFlgRobotCoti"
  permission_db_id: 230
  tables_read: ['planobra', 'cotizacion_sisego']
  views: ['v_carga_archivo_robot']
---

# Sub-Flujo de Conmutación de Bandera Robot RPA e Inspección de Tramas de Integración (`/cambiarFlgRobotCoti`)

> **Identificador del Flujo:** `FL-FIJ-SUB-033-04-BANDERA-ROBOT-TRAMAS`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_bandeja_cotizacion_individual.php`  
> **Permiso DB:** `182` (`Bandeja Cotización Sisegos`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/cambiarFlgRobotCoti`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`bandeja_cotizacion_pin_sisego.md`](../bandeja_cotizacion_pin_sisego.md)  
> **Historias Hijas:** `HU-FIJ-033-04`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-FIJ-020`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Normar la gobernanza de automatización robótica (RPA) y la inspección forense de comunicaciones de integración para cotizaciones individuales Sisego. Este subproceso permite alternar en tiempo real la bandera de procesamiento automatizado (`flg_robot`) para habilitar o suspender la intervención de bots de cotización automática sobre el expediente, examinar la justificación histórica de expedientes previamente rechazados en el modal `#modalobsRechazo`, e inspeccionar las tramas de datos intercambiadas con Sisego y SigoPlus en la ventana modal `#modalTrama`.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Bot RPA de Cotización | Sistema Orquestador / HubLean Core |
|---|:---:|:---:|:---:|
| **1. Conmutación de Bandera Robot** | **A / R** | I | **S** (Alterna `flg_robot` y refresca grilla) |
| **2. Inspección de Motivo Histórico** | **A / R** | I | **S** (Puebla y abre `#modalobsRechazo`) |
| **3. Auditoría Forense de Tramas** | **A / R** | I | **S** (Recupera payload de integración en `#dtTrama`) |
| **4. Ejecución Desasistida por Bot** | I | **A / R** (Si `flg_robot = 1`) | **S** (Fiscaliza procesamiento automatizado) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada y Autenticación RBAC
1. **Autenticación y Autorización RBAC:** Sesión activa con el Permiso DB `182` (**`Bandeja Cotización Sisegos`**, Menú Padre `230` - `Cotización`, Módulo `2` - Red Fija), asignado a **`GESTOR DE OBRA` (Perfil Gestor de Cotizaciones / TDP [92] - TDP)** y **`ADMINISTRADOR` (Perfil Administrador TDP [4])**.
2. **Identificador Unívoco de Cotización:** Código de cluster o identificador Sisego capturado desde la fila de la grilla.
3. **Indicador de Procesamiento Robótico (`RN-FIJ-020`):** Bandera binaria en base de datos (`flg_robot` con valor `1` para autorizado y `0` o `null` para suspendido/manual).

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Conmutación Dinámica de la Bandera Robot RPA
1. En la grilla de cotizaciones `/getBandejaCotizacionIndividual`, el gestor acciona el botón del robot en la columna de acciones de un expediente.
2. La interfaz captura el atributo `data-codigo_cotizacion`.
3. El cliente transmite la solicitud de alternancia hacia `/cambiarFlgRobotCoti`.
4. El backend invoca la actualización en el modelo:
   - Alterna el valor de la bandera `flg_robot` en `cotizacion_analisis`.
   - Registra el evento de auditoría con la identidad del usuario y fecha.
   - Reconstruye la grilla de cotizaciones con el nuevo indicador visual.
5. El frontend reemplaza la grilla en `#contTabla` y notifica la actualización del indicador.

### 3.2 Inspección de Observación de Rechazo Histórico
1. Para expedientes en estado cancelado o devuelto, el operador pulsa el control de visualización de observación de rechazo.
2. La interfaz extrae los atributos asociados a la fila: fecha de rechazo, texto de observación y usuario actuante.
3. Puebla los campos informativos en `#fechaRechazo`, `#observacionText` y `#usuarioRech`.
4. Despliega la ventana modal de solo lectura `#modalobsRechazo`, permitiendo auditar las causas de desestimación sin alterar el expediente.

### 3.3 Inspección Forense de Tramas de Integración Sisego
1. El gestor acciona el control de inspección de trama en la grilla.
2. El cliente solicita los datos de intercambio al servicio `/getTramaBySisego` (o `/getTramaByCodigo`).
3. El backend recupera los registros de la bitácora de integración (`log_tramas_sigoplus`):
   - Estructura de la trama JSON transmitida.
   - Código de respuesta HTTP y mensaje del servidor remoto.
   - Marca de tiempo del intercambio.
4. El frontend inyecta la información en la tabla `#dtTrama` y abre el diálogo modal `#modalTrama`.
5. El operador revisa el log técnico de integración y cierra la ventana retornando a la consola.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Gestión Robot y Auditoría]) --> SeleccionarAccion{"¿Modalidad Operativa Seleccionada en Grilla?"}
    
    SeleccionarAccion -- "Conmutar Flag Robot" --> ClicRobot["Operador Pulsa Control Robot en Fila de Cotización"]
    ClicRobot --> TransmitirToggle["Solicitar Alternancia de Bandera hacia cambiarFlgRobotCoti"]
    TransmitirToggle --> ActualizarBD["Invertir Valor de flg_robot en cotizacion_analisis"]
    ActualizarBD --> AsentarAuditoria["Registrar Modificación en Bitácora de Auditoría"]
    AsentarAuditoria --> RefrescarGrilla["Regenerar Grilla y Actualizar Icono Visual"]
    RefrescarGrilla --> FinRobot([🔴 Fin: Bandera Robot Actualizada])
    
    SeleccionarAccion -- "Ver Observación de Rechazo" --> ClicObservacion["Operador Pulsa Icono de Motivo de Rechazo"]
    ClicObservacion --> ExtraerDatosFila["Extraer Fecha, Justificación y Usuario desde Registro"]
    ExtraerDatosFila --> DesplegarModalObs["Poblar y Desplegar Modal modalobsRechazo"]
    DesplegarModalObs --> CierreObs["Operador Audita Causal y Cierra Ventana"]
    CierreObs --> FinObs([🔴 Fin: Causal de Rechazo Fiscalizada])
    
    SeleccionarAccion -- "Inspeccionar Trama Sisego" --> ClicTrama["Operador Pulsa Control de Trama de Integración"]
    ClicTrama --> ConsultarTrama["Recuperar Historial de Intercambio desde Repositorio de Tramas"]
    ConsultarTrama --> DesplegarModalTrama["Poblar Grilla dtTrama y Abrir Modal modalTrama"]
    DesplegarModalTrama --> CierreTrama["Operador Revisa Payload y Cierra Ventana"]
    CierreTrama --> FinTrama([🔴 Fin: Trama de Integración Verificada])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Obra TDP
    participant UI as Consola Web (/getBandejaCotizacionIndividual)
    participant Modal as Ventanas Modales (#modalobsRechazo / #modalTrama)
    participant Backend as Controlador de Cotizaciones
    participant Repositorio as Repositorio Base de Datos

    alt Conmutación de Bandera Robot RPA
        Gestor->>UI: Clic en botón robot de un expediente
        UI->>Backend: Transmite petición POST a /cambiarFlgRobotCoti con código
        Backend->>Repositorio: Alterna bandera flg_robot en cotizacion_analisis
        Backend->>Backend: Reconstruye grilla de cotizaciones
        Backend-->>UI: Retorna grilla actualizada
        UI->>UI: Refresca #contTabla con nuevo indicador visual
        UI-->>Gestor: Despliega grilla con estado robot actualizado
    else Inspección de Trama de Integración
        Gestor->>UI: Clic en inspección de trama
        UI->>Backend: Solicita trama con código Sisego (/getTramaBySisego)
        Backend->>Repositorio: Consulta bitácora de integración log_tramas_sigoplus
        Repositorio-->>Backend: Retorna payload, fecha y respuesta de servidor
        Backend-->>UI: Retorna estructura de trama
        UI->>Modal: Puebla grilla #dtTrama y despliega modal #modalTrama
        Gestor->>Modal: Examina payload de integración y pulsa cerrar
        Modal-->>UI: Oculta modal y restituye foco
    end
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/cambiarFlgRobotCoti` | Alternancia del valor de la bandera `flg_robot` |
| **Consola Web** | Petición Asíncrona POST | `/getTramaBySisego` | Consulta de la trama de integración por código Sisego |
| **Controlador Orquestador** | PHP CodeIgniter | `C_bandeja_cotizacion_individual -> cambiarFlgRobotCoti` | Actualización de bandera y refresco de grilla |
| **Controlador Orquestador** | PHP CodeIgniter | `C_bandeja_cotizacion_individual -> getTramaBySisego` | Recuperación de logs técnicos de intercambio |
| **Modelo de Cotización** | Actualización Relacional | `m_bandeja_cotizacion_individual -> updateFlgRobot` | Sentencia DML sobre `cotizacion_analisis` |
| **Componentes UI** | Diálogos Modales Bootstrap | `#modalobsRechazo`, `#modalTrama` | Ventanas flotantes de auditoría forense |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad de Sesión** | `MSG-FIJ-001` | Sesión inactiva al ejecutar operación | Mesa de Ayuda / Soporte de Acceso | Redirecciona al login del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 182 | Seguridad y Accesos TI | Inhabilita controles operativos | `"Acceso denegado: Se requiere Permiso DB 182 para gestionar cotizaciones individuales de Sisegos."` |
| **Ausencia de Tramas Registradas** | `MSG-FIJ-768` | Expediente sin tramas de integración en log | Soporte de Integración | Despliega modal indicando ausencia de datos | `"No hay datos"` |
| **Fallo en Conmutación de Bandera** | `MSG-FIJ-097` | Error de base de datos al alternar robot | Soporte Técnico / Base de Datos | Emite notificación de error | `"Error Interno"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** Toda operación exige Permiso DB `182` activo.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** La conmutación de bandera y la consulta de tramas asientan trazabilidad en bitácoras.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** El expediente conserva su estado operativo durante la gestión de bandera robot.
- **`RN-FIJ-020` (Gobernanza de Indicador Robot):** La activación o desactivación de la bandera Robot restringe o autoriza el procesamiento automático de la cotización por bots RPA.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 4: Gobernanza de Bandera Robot RPA y Auditoría Forense [HU-FIJ-033-04]
* **Propósito Operativo:** Conmutar el indicador de automatización robótica de cotizaciones y proveer trazabilidad forense de motivos de rechazo y tramas de integración.
* **Criterios de Entrada:** Selección de una cotización en grilla `/getBandejaCotizacionIndividual`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Alternancia Robótica:** Invierte el estado binario de `flg_robot` autorizando o pausando bots RPA.
  - **Eje 2: Auditoría de Rechazo:** Exhibe motivo, justificación y usuario actuante en ventana de solo lectura.
  - **Eje 3: Inspección de Tramas:** Recupera el payload intercambiado con Sisego desde `log_tramas_sigoplus`.
* **Resultado y Efecto de Negocio:** Control operativo fino sobre la automatización robótica y respaldo técnico transparente ante discrepancias con Sisego.
* 📌 **Traza Legacy de Verificación:** Controlador `C_bandeja_cotizacion_individual.php` (`cambiarFlgRobotCoti()`, `getTramaBySisego()`) y vista `v_bandeja_cotizacion_individual.php`.

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Bots RPA de Cotización:** Leen el campo `flg_robot` para decidir si procesan la cotización de forma desasistida.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Conmutación Exitosa de Bandera Robot
* **Dado que** el Gestor de Obra visualiza una cotización con robot habilitado (`flg_robot = 1`),
* **Cuando** pulsa el control de robot en la grilla,
* **Entonces** el sistema actualiza la bandera a `0`, refresca la grilla reflejando la desactivación y suspende el procesamiento automatizado por bots RPA.

#### Escenario 2: Inspección de Trama de Integración
* **Dado que** el operador requiere auditar la comunicación técnica con Sisego,
* **Cuando** acciona el control de trama en la grilla,
* **Entonces** el sistema consulta `log_tramas_sigoplus`, compila la grilla `#dtTrama` y despliega la ventana modal `#modalTrama`.
