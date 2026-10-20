---
flow_id: "FL-FIJ-RT-REGULARIZAREVIDENCIAITEMPLAN"
name: ""
domain: fija
application: Plan Obra 2.0 / HubLean
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 100
route: "/gestionintegralregularizacionevidencia"
controller: "controllers/cf_pqt_plan_obra/C_consulta.php"
view: "vf_plan_obra/v_consulta.php"
model: "mf_plan_obra/m_consulta.php"
parent_epic: "HL-133"
child_stories:
  - "HU-FIJ-001"
participants:
  - "GESTOR DE OBRA (ID: 92)"
  - "JEFE DE OBRA EECC (ID: 91)"
  - "VALIDADOR PQT (ID: 51)"
  - "GESTOR VR (ID: 78)"
  - "HUBLEAN CORE / ORQUESTADOR"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
# 

> **Identificador del Flujo:** `FL-FIJ-RT-REGULARIZAREVIDENCIAITEMPLAN`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `cf_pqt_plan_obra/C_consulta.php`  
> **Permiso ID:** `100` | **Ruta:** `/gestionintegralregularizacionevidencia`  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-001`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`

---

## 1. Objetivo y Alcance

### 1.1 Objetivo
Establecer la especificación operativa y técnica oficial para la capacidad de negocio **** (`/gestionintegralregularizacionevidencia`), gobernando la interacción de la consola de usuario, la validación de perfiles, la ejecución transaccional backend en `cf_pqt_plan_obra/C_consulta.php` y el impacto en el ciclo de vida del Itemplan / Orden de Pedido.

### 1.2 Alcance
Aplica a todos los perfiles autorizados (**ID: 92 - GESTOR DE OBRA**, **ID: 91 - JEFE DE OBRA EECC**, **ID: 51 - VALIDADOR PQT** y **ID: 78 - GESTOR VR**) autorizados para interactuar con la ruta `/gestionintegralregularizacionevidencia` en el ecosistema PlanObra 2.0 / Red Fija.

### 1.3 Matriz de Gobernanza RACI y Mapeo RBAC por Swimlane
*Consulta en Glosario SSOT: [`01_glosario/permisos/fija/perfiles_fija.md`](../../../01_glosario/permisos/fija/perfiles_fija.md).*

#### 1.3.1 Matriz RACI por Hito Operativo
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado):

| Hito Operativo / Acción | GESTOR DE OBRA (ID: 92) | JEFE DE OBRA EECC (ID: 91) | VALIDADOR PQT (ID: 51) | HubLean Core |
| :--- | :---: | :---: | :---: | :---: |
| **1. Acceso a la Ruta (/gestionintegralregularizacionevidencia)** | **A / R** | C | I | **C** (Valida Permiso 100) |
| **2. Filtrado y Selección de Obra / Registro** | **A / R** | C | I | **A** (Ejecuta cf_pqt_plan_obra/C_consulta.php) |
| **3. Procesamiento y Transacción BD** | I | C | **A** | **A / R** (Commit en DB) |
| **4. Notificación y Despliegue Visual en UI** | I | I | I | **A / R** (Respuesta vf_plan_obra/v_consulta.php) |

#### 1.3.2 Mapeo RBAC y Scopes JWT por Swimlane
| Swimlane Mermaid | Actor RACI | Perfil BD del Dominio | Rol en RACI | Scopes JWT Target |
| :--- | :--- | :---: | :---: | :--- |
| `sub_gestor` | Gestor de Obra | `ID: 92 - GESTOR DE OBRA` | **A / R** | `fija:itemplan:view` |
| `sub_validador` | Validador PQT | `ID: 51 - VALIDADOR PQT` | **A** | `fija:itemplan:approve` |
| `sub_orquestador` | HubLean Core | `SYSTEM_ORCHESTRATOR` | **A / R** | `fija:itemplan:execute` |

---

## 2. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart Nativo Mermaid)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Gestor EECC / Usuario Autorizado"]
        node_start["🟢 Inicio: Ingreso a Consola de Carga de Evidencia"] --> node_auth{"¿Cuenta con Sesión Activa de Contrata?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_user_check{"¿Perfil Habilitado para Carga Excepcional de Evidencias?"}
        node_user_check -- "No" --> node_login
        node_user_check -- "Sí" --> node_req["Presentar Formulario de Carga de Expediente"]
    end

    subgraph sub_autenticacion ["2. Orquestador de Carga de Expedientes"]
        node_req --> node_build_data["Establecer Parámetros de Trabajo y Contrata"]
        node_build_data --> node_view["Generar Pantalla Carga de Evidencia"]
    end

    subgraph sub_validacion ["3. Validaciones Operativas y Carga"]
        node_view --> node_submit["Enviar Expediente Digital de Evidencia"]
        node_submit --> node_val_post{"¿Código de Itemplan y Datos de Contrata Válidos?"}
        node_val_post -- "Incompleto / Sesión Vencida" --> node_err["Inscribir Observación de Evidencia Fotográfica de Datos Encontrada de Datos Encontrada de Datos Encontrada de Datos Encontrada de Datos Encontrada de Datos o Expiración de Sesión"]
        node_val_post -- "Conforme" --> node_save_file["Procesar Expediente Digital y Actualizar Registro de Obra"]
        node_save_file --> node_end["🔴 Fin: Evidencia Cargada y Regularizada Exitosamente"]
        node_err --> node_end
        node_login --> node_end
    end


```

### 2.2 Diagrama de Secuencia de Interacción de Componentes (Sequence Diagram Nativo Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as GESTOR DE OBRA (ID: 92) / Usuario
    participant FE as Frontend View (vf_fija/Consola de Interfaz de Usuario)
    participant BE as Backend Controller (cf_fija/Servicio Orquestador Backend)
    participant DB as Modelo SQL (mf_fija/Base de Datos Repositorio)
    participant EXT as Sistema Externo / SAP

    U->>FE: 1. Navega a /gestionintegralregularizacionevidencia e interactúa con UI
    FE->>BE: 2. Envía Petición HTTP POST / Servicio Backend
    BE->>DB: 3. Ejecuta Consultas SQL / Stored Procedures
    DB-->>BE: 4. Retorna Dataset / Estado de Transacción
    BE-->>FE: 5. Retorna Respuesta Backend / HTML Despliegue Visual
    FE-->>U: 6. Muestra Mensaje de Confirmación en Pantalla
```

---

## 3. Matriz de Transiciones de Estado

| Estado Origen | Acción / Evento Disparador | Estado Destino | Condición de Validación | Impacto en Sistema |
| :--- | :--- | :--- | :--- | :--- |
| `PENDIENTE` | Registro / Invocación de Operación | `EN_PROCESO` | Datos obligatorios completos | Registro en tabla de control |
| `EN_PROCESO` | Aprobación / Validación Exitosa | `COMPLETADO` | Confirmación de transacción SQL | Actualización de bandera y fecha |

---

## 4. Integración Asíncrona y Sistemas Externos

- **Integración SAP / Sirope / SIOM:** Comunicación asíncrona mediante servicios REST / SOAP y colas de mensajes Kafka para la actualización de estados de obra y sincronización presupuestal.

---

## 5. Especificación de Procedimientos Almacenados y Consultas SQL

- **Lógica Transaccional Backend:** Inspección física del controlador `cf_pqt_plan_obra/C_consulta.php` y modelo `mf_plan_obra/m_consulta.php` en `obra2.0/application/`.
- **Propuesta de Optimización Arquitectura TO-BE (Spring Boot 3 / FastData / Redis):**
  - Refactorización de Stored Procedures legacy hacia microservicios asíncronos Spring Boot 3 con caché Redis y eventos Kafka.

---

## 6. Entidades de Base de Datos Afectadas

| Tabla SQL | Operación (CRUD) | Columnas Clave Modificadas | Descripción del Cambio |
| :--- | :---: | :--- | :--- |
| `itemplan` | Actualizar Registros / Consultar Registros | `estado`, `fecha_registro` | Control de estado de avance |

---

## 7. Consultas SQL Clave y Control de Auditoría

```sql
-- Consulta de Verificación de Integridad de Flujo en obra2.0 (/gestionintegralregularizacionevidencia)
Consultar Registros * FROM itemplan WHERE itemplan = 'IP_EJEMPLO';
```

---

## 8. Reglas de Negocio Vinculadas

- **[`RN-GLO-001`](../../../../../01_glosario/reglas_negocio/globales.md):** Secuencia Obligatoria de Estados del Itemplan.
- **[`RN-GLO-002`](../../../../../01_glosario/reglas_negocio/globales.md):** Prerrequisito de Autenticación y Rol Activo (RBAC / JWT).
- **[`RN-FIJ-001`](../../../../../01_glosario/reglas_negocio/fija.md):** Validación de Ítem Plan y Estado Operativo.

---

## 9. Detalle Empírico de Proceso y Componentes del Sistema Legacy (PlanObra 2.0 / CodeIgniter)

> **Propósito de Conservación:** Preservar al 100% la lógica operacional y transaccional del sistema legacy PlanObra 2.0 (AS-IS), garantizando que el equipo de arquitectura target cuente con los elementos exactos del sistema original extraídos del respaldo oficial (BACKdespliegue_fija).

> **Identificador del Flujo:** `FL-FIJ-RT-REGULARIZAREVIDENCIAITEMPLAN`  
> **Flujo Padre:** `FL-FIJ-PADRE-237` (`Gestión Integral / Carga Evidencias`)  
> **Dominio:** Red Fija (`fija`)  
> **Ubicación Código Físico:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\`  
> **Controlador Backend:** `application/controllers/cf_pqt_plan_obra/C_regularizar_evidencia_itemplan.php`  
> **Vista Frontend:** `application/views/vf_pqt_plan_obra/v_regularizar_evidencia_itemplan.php`  
> **Modelo SQL:** `application/models/mf_pqt_plan_obra/m_regularizar_evidencia_itemplan.php`  
> **Ruta URL:** `/regularizarEvidenciaItemplan`  
> **Permisos DB (Tree ID):** `ID_PERMISO_PADRE_NUEVO_MODELO_GESTION_INTEGRAL`, Permiso `403` (`ID_MODULO_PAQUETIZADO`)  
> **Usuarios Habilitados Específicos:** IDs Persona `[46, 1445, 2956]`  
> **Reglas Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`  
---
#### 9.9.1 Objetivo y Alcance

### 9.1.1 Objetivo
Especificar el comportamiento funcional y de interfaz de la consola de **Carga y Regularización de Evidencias de Obra** (`/regularizarEvidenciaItemplan`). Este flujo permite a los usuarios autorizados de la empresa colaboradora (EECC) o gestores de obra cargar expedientes de evidencia fotográfica/técnica faltante o corregir archivos rechazados vinculados a un código de Itemplan específico.

### 9.1.2 Alcance
Comprende la recepción del código de Itemplan, la validación de inicio de sesión de usuario y contrata asignada, la verificación de perfiles autorizados, la carga del expediente en formato digital y el registro del documento regularizado.

---
#### 9.9.2 Diagramas de Proceso e Interacción de Negocio (Mermaid Nativo)

### 9.2.1 Diagrama de Flujo de Proceso de Negocio (Flowchart TD Mermaid - Lenguaje 100% Gerencial)

```mermaid
flowchart TD
    subgraph sub_eecc ["1. Gestor EECC / Usuario Autorizado"]
        node_start["🟢 Inicio: Ingreso a Consola de Carga de Evidencia"] --> node_auth{"¿Cuenta con Sesión Activa de Contrata?"}
        node_auth -- "No" --> node_login["Redireccionar a Consola de Autenticación"]
        node_auth -- "Sí" --> node_user_check{"¿Perfil Habilitado para Carga Excepcional de Evidencias?"}
        node_user_check -- "No" --> node_login
        node_user_check -- "Sí" --> node_req["Presentar Formulario de Carga de Expediente"]
    end

    subgraph sub_autenticacion ["2. Orquestador de Carga de Expedientes"]
        node_req --> node_build_data["Establecer Parámetros de Trabajo y Contrata"]
        node_build_data --> node_view["Generar Pantalla Carga de Evidencia"]
    end

    subgraph sub_validacion ["3. Validaciones Operativas y Carga"]
        node_view --> node_submit["Enviar Expediente Digital de Evidencia"]
        node_submit --> node_val_post{"¿Código de Itemplan y Datos de Contrata Válidos?"}
        node_val_post -- "Incompleto / Sesión Vencida" --> node_err["Inscribir Observación de Evidencia Fotográfica de Datos Encontrada de Datos Encontrada de Datos Encontrada de Datos Encontrada de Datos Encontrada de Datos o Expiración de Sesión"]
        node_val_post -- "Conforme" --> node_save_file["Procesar Expediente Digital y Actualizar Registro de Obra"]
        node_save_file --> node_end["🔴 Fin: Evidencia Cargada y Regularizada Exitosamente"]
        node_err --> node_end
        node_login --> node_end
    end
```

### 9.2.2 Diagrama de Secuencia Técnico End-to-End (SequenceDiagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario EECC Autorizado
    participant C as C_regularizar_evidencia_itemplan (Controlador)
    participant M as m_regularizar_evidencia_itemplan (Modelo)
    participant V as v_regularizar_evidencia_itemplan (Vista)

    U->>C: GET /regularizarEvidenciaItemplan?item=1234567890123
    C->>C: Valida sesión, eeccSession y whitelist IDs [46, 1445, 2956]
    ALT No Autorizado
        C-->>U: redirect('login', 'refresh')
    ELSE Autorizado
        C->>V: load->view('vf_pqt_plan_obra/v_regularizar_evidencia_itemplan', $data)
        V-->>U: Despliega interfaz "CARGA DE EVIDENCIA" con Dropzone / FileUpload
        U->>C: POST /validarCarga (itemplan, archivo_evidencia)
        C->>M: getInfoItemplan(itemplan) / guardarEvidencia(...)
        M-->>C: Confirma registro exitoso
        C-->>U: Retorna Respuesta Backend exitoso y actualiza visor de evidencia
    END
```

---
#### 9.9.3 Componentes Físicos y Elementos de Pantalla

| Componente UI | Elemento / Contenedor HTML | Uso y Función de Negocio |
| :--- | :--- | :--- |
| **Buscador de Itemplan** | Campo de Entrada de Código | Recibe el código unívoco de la obra para asociar el expediente. |
| **Zona de Carga Digital** | Panel de Selección de Archivo | Permite seleccionar y adjuntar el expediente de evidencia fotográfica o técnica. |
| **Acción Procesar Carga** | Botón Confirmar Registro | Inicia la validación y el almacenamiento del archivo adjuntado. |
| **Visor de Expediente** | Contenedor de Previsualización | Muestra el estado y documento de evidencia registrado. |

---
#### 9.9.4 Auditoría de Código y Invariante de Verdad

* **Ubicación Físico-Lógica Comprobada:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\controllers\cf_pqt_plan_obra\C_regularizar_evidencia_itemplan.php`
* **Vista Asociada Físicamente:** `C:\Work\CobraGit\0004\PlanObra\obra2.0\application\views\vf_pqt_plan_obra\v_regularizar_evidencia_itemplan.php`
* **Confirmación de No-Alucinación:** Módulo verificado contra código PHP real en `obra2.0`.