---
flow_id: "FLUJO-MAS-GES-REGU-EVIDENCIA"
name: "Flujo de Gestión de Obras: Regularización Masiva de Evidencias en AWS S3"
domain: "mas_despliegue"
subdomain: "gestion_obras"
application: "Plan Obra 2.1 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-MAS-GES-016"
  antecessor_stories: []
  successor_stories:
    - "HU-MAS-GES-008"
    - "HU-MAS-GES-010"
legacy_trace:
  route: "reguEviIpMasDespliegue"
  permission_db_id: 332
  module_parent_id: 54
  controller: "controllers/cf_pqt_plan_obra/C_regularizar_evidencia_itemplan_masivo.php"
  view: "views/vf_pqt_plan_obra/v_regularizar_evidencia_itemplan_masivo.php"
  module_js:
    - "public/jquery.numeric/jquery.numeric-min.js"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
  database: "Aurora PostgreSQL (DB)"
applicable_business_rules:
  - "RN-MAS-001"
  - "RN-MAS-004"
  - "RN-GLO-001"
  - "RN-GLO-002"
---

# Flujo de Gestión de Obras: Regularización Masiva de Evidencias en AWS S3

> **Identificador:** `FLUJO-MAS-GES-REGU-EVIDENCIA`  
> **Propósito Operativo:** Administrar la consola de contingencia y carga masiva de evidencias fotográficas y archivos técnicos de campo para expedientes de Más Despliegue. Este flujo permite subsanar obras que carecen de evidencias completas o que sufrieron interrupciones en la transmisión móvil original, validando la pertenencia de las imágenes al Itemplan y estación correspondientes, subiendo de forma inmutable los archivos al bucket oficial de **AWS S3** y actualizando la entidad `itemplan_evidencia` para destrabar el proceso de validación técnica y liquidación.  
> **Ruta Legacy de Acceso:** Menú Principal -> Proceso + Despliegues -> *Regularización Evidencia* (`/reguEviIpMasDespliegue`) | Permiso DB: `332` (Padre `54`)  
> **Dominio:** Más Despliegue (`mas_despliegue`) | **Subdominio:** Gestión de Obras (`gestion_obras`)  

---

## 1. Objetivo y Alcance Funcional

### 1.1 Propósito Operativo
Garantizar la disponibilidad inmutable de las pruebas de ejecución física en campo exigidas por la normativa técnica de Telefónica:

1. **VALIDACIÓN PREVIA DE REQUISITOS DEL ITEMPLAN (`/validarCarga`):**  
   Verificación en tiempo real de que el Itemplan ingresado:
   - Existe en `planobra`.
   - Pertenece a la Empresa Colaboradora de la sesión.
   - Requiere formalmente la regularización de evidencias (obras en ejecución o pre-liquidación sin archivo completo).
2. **CARGA BATCH DE ARCHIVOS Y MULTI-SUBIDA A AWS S3 (`/cargarEvidenciaLiquiPINMasivoMasDespliegue`):**  
   Recepción de múltiples archivos fotográficos (formatos `.jpg`, `.png`, `.pdf`), creación de estructura de directorios y subida segura mediante SDK oficial de AWS S3.
3. **PERSISTENCIA Y ENLACE DE EVIDENCIAS:**  
   Inserción de metadatos (nombre de archivo, URL firmada/ruta S3, peso, fecha y estación) en `itemplan_evidencia` e `itemplan_valida_evidencia`.
4. **TRAZABILIDAD DE AUDITORÍA Y CONTROL DE CARGA:**  
   Inserción en `log_carga_evidencias` registrando el usuario ejecutor, cantidad de imágenes subidas y timestamp.

### 1.2 Matriz RACI
(**R** = Responsible/Ejecuta, **A** = Accountable/Aprueba, **C** = Consulted/Valida, **I** = Informed/Notificado, **S** = Support/Soporte):

| Actividad Operativa / Fase | Empresa Colaboradora (EECC) | Supervisor Técnico (TDP) | Gestor de Despliegue (TDP) | HubLean / Backend Core | Repositorio AWS S3 |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. Validación de Itemplan** | **A / R** | C | I | **S** (Valida Requisitos) | - |
| **2. Carga y Subida de Lote Fotográfico** | **A / R** | I | I | **R** (Valida Archivos) | **S** (Almacena S3) |
| **3. Registro y Habilitación de Validación** | I | **A** (Recibe Evidencias) | C | **R** (Actualiza Flags) | - |

---

## 2. Diagramas del Proceso (Mermaid Nativo)

### 2.1 Diagrama de Navegación Operativa (Flowchart TD)

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso y Validación de Obra (DB 332)"]
        start_node(["🟢 Inicio: Acceso a Regularización de Evidencia"]) --> check_auth{"❓ ¿Sesión Activa y Permiso 332?"}
        check_auth -- "No" --> redirect_login["🔴 Redirigir a Login"]
        check_auth -- "Sí" --> load_view["📋 Cargar Consola de Regularización"]
        load_view --> input_itemplan["📝 Ingresar Código de Itemplan"]
        input_itemplan --> validate_ip{"❓ ¿Itemplan Apto para Carga?"}
        validate_ip -- "No: Ya tiene evidencia / Estado no apto" --> alert_ip["⚠️ Error: El Itemplan no cumple los requisitos para carga"]
        alert_ip --> input_itemplan
        validate_ip -- "Sí: Conforme" --> unlock_upload["🔓 Habilitar Panel de Carga de Archivos"]
    end

    subgraph S2 ["2. Carga Batch y Transferencia a Cloud"]
        unlock_upload --> select_files["📁 Seleccionar Archivos Fotográficos (Lote)"]
        select_files --> submit_upload["👆 Confirmar Subida: Invocar cargarEvidenciaLiquiPIN"]
        submit_upload --> check_files{"❓ ¿Archivos Válidos?"}
        check_files -- "No" --> alert_files["⚠️ Error: Debe seleccionar archivos válidos"]
        alert_files --> select_files

        check_files -- "Sí" --> transfer_s3["☁️ Subir Objetos Binarios a Bucket AWS S3"]
        transfer_s3 --> s3_status{"❓ ¿Subida a AWS S3 Exitosa?"}
        s3_status -- "Fallo" --> alert_s3["⚠️ Error: Problema con la carga del archivo en AWS S3"]
        alert_s3 --> select_files
        s3_status -- "Éxito" --> insert_db["📝 Insertar Registros en itemplan_evidencia"]
    end

    subgraph S3 ["3. Persistencia y Cierre"]
        insert_db --> log_evidence["📝 Inserción en log_carga_evidencias"]
        log_evidence --> notify_ok["🔔 Notificar: 'Evidencias regularizadas con éxito'"]
        notify_ok --> end_node(["🔴 Fin: Proceso Concluido"])
    end
```

### 2.2 Diagrama de Secuencia E2E (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    actor Contrata as Empresa Colaboradora (EECC)
    participant UI as Consola Web (/reguEviIpMasDespliegue)
    participant Core as Backend HubLean (C_regularizar_evidencia_itemplan_masivo)
    participant S3Service as Servicio Cloud AWS S3
    participant ModelEvi as m_regularizar_evidencia_itemplan
    participant DB as Aurora PostgreSQL (DB)

    Contrata->>UI: 1. Accede a /reguEviIpMasDespliegue
    UI->>Core: 2. GET /reguEviIpMasDespliegue
    Core->>Core: 3. Validar sesión y permiso DB 332
    Core-->>UI: 4. Carga vista con input de Itemplan

    Contrata->>UI: 5. Ingresa Itemplan y pulsa Validar
    UI->>Core: 6. POST /validarCarga (itemplan)
    Core->>ModelEvi: 7. getInfoItemplan(itemplan, idEECC)
    ModelEvi->>DB: 8. SELECT * FROM planobra WHERE itemplan = ?
    DB-->>ModelEvi: 9. Estado de obra y verificación
    Core-->>UI: 10. JSON { error: 0, msj: "Habilitado para carga" }

    Contrata->>UI: 11. Adjunta lote de fotos y confirma subida
    UI->>Core: 12. POST /cargarEvidenciaLiquiPINMasivoMasDespliegue (itemplan, FILES: files)
    loop Por cada archivo fotográfico
        Core->>S3Service: 13. PutObjectRequest(bucket, key, fileStream)
        S3Service-->>Core: 14. ETag / Confirmación S3
        Core->>ModelEvi: 15. insertEvidenciaPIN(dataFoto)
        ModelEvi->>DB: 16. INSERT INTO itemplan_evidencia VALUES (...)
    end
    Core->>ModelEvi: 17. insertLogCargaEvidencias(logData)
    ModelEvi->>DB: 18. INSERT INTO log_carga_evidencias VALUES (...)
    Core-->>UI: 19. JSON { error: 0, msj: "Carga completada exitosamente." }
    UI->>UI: 20. Despliega confirmación y limpia formulario
```

---

## 3. Catálogo de Insumos y Componentes de Interfaz

### 3.1 Controles de la Consola Principal (`/reguEviIpMasDespliegue`)
| Control UI | Selector DOM / ID | Tipo Funcional | Opciones / Catálogo | Validación y Restricción |
|---|---|---|---|---|
| **Input Itemplan** | `#txtItemplan` | Input Texto | Alfanumérico (13 dígitos) | Obligatorio. Obra a regularizar. |
| **Botón Validar Itemplan** | `#btnValidarIp` | Botón Acción | Texto: "Validar Obra" | Invoca `/validarCarga`. |
| **Input Selector Archivos** | `#fileEvidencias` | Input File Múltiple | Formatos `.jpg`, `.png`, `.pdf` | Obligatorio tras validación exitosa. |
| **Botón Cargar Evidencias** | `#btnCargarArchivos` | Botón Primario | Texto: "Subir a AWS S3" | Dispara la subida y registro. |

---

## 4. Matriz de Excepciones y Respuestas de Control

| Causa / Disparador del Error | Código Formal SSOT | Código Técnico / Excepción Legacy | Área Responsable | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| Sesión inactiva al operar | `MSG-MAS-EVI-001` | `$logedUser == null` | SEGURIDAD / RBAC | Redirección a login | "Su sesión ha expirado, ingrese nuevamente!!" |
| Itemplan vacío | `MSG-MAS-EVI-002` | `empty($itemplan)` | GESTIÓN DE OBRAS | Bloqueo preventivo | "Debe ingresar el itemplan para filtrar!!" |
| Itemplan no cumple requisitos | `MSG-MAS-EVI-003` | Validación en base de datos | GESTIÓN DE OBRAS | Bloqueo preventivo | "El itemplan no cumple lo requisitos para realizar la carga!!" |
| Itemplan ya cuenta con evidencias | `MSG-MAS-EVI-004` | `countEvidencia > 0` | GESTIÓN DE OBRAS | Alerta en validación | "El itemplan ya cuenta con evidencia!!" |
| Fallo en comunicación con AWS S3 | `MSG-MAS-EVI-005` | Error en SDK S3 | ARQUITECTURA / CLOUD | Notificación de error | "Hubo un problema con la carga del archivo en AWS S3, comuniquese con el administrador" |

---

## 5. Reglas de Negocio Vinculadas (SSOT)

* **`RN-MAS-001` (Integridad de Datos de Obra):** Toda evidencia fotográfica debe ligarse a un Itemplan y estación física válida.
* **`RN-MAS-004` (Custodia de Evidencias en Liquidación):** Las imágenes almacenadas en AWS S3 garantizan la inalterabilidad probatoria de la obra.
* **`RN-GLO-001` (Auditoría Inmutable):** Registro en `log_carga_evidencias`.
* **`RN-GLO-002` (RBAC):** Requiere permiso DB `332`.

---

## 6. Desglose Operacional y Criterios de Aceptación (Base para Jira)

### 6.1 Capacidades Operativas
* **Capacidad 1: Validación Previa de Expediente:** Control para impedir cargas en obras no habilitadas o con archivos existentes.
* **Capacidad 2: Transferencia Segura a AWS S3:** Almacenamiento cloud escalable e inmutable.
* **Capacidad 3: Habilitación de Validación Técnica:** Desbloqueo de expedientes para la supervisión técnica.

### 6.2 Criterios de Aceptación (BDD)
* **Escenario 1: Regularización Exitosa de Evidencias:**
  * **Dado que** un usuario con permiso 332 valida un Itemplan apto y adjunta 5 fotos técnicas,
  * **Cuando** pulsa "Subir a AWS S3",
  * **Entonces** el sistema almacena los 5 objetos en S3, persiste los registros en `itemplan_evidencia`, genera el log y habilita la obra para su validación en la bandeja correspondiente.

* **Escenario 2: Bloqueo por Itemplan con Evidencias Completas:**
  * **Dado que** una obra ya cuenta con todas sus evidencias fotográficas registradas,
  * **Cuando** el usuario intenta ingresarla en la consola,
  * **Entonces** el sistema bloquea el paso indicando: `"El itemplan ya cuenta con evidencia!!"` (`MSG-MAS-EVI-004`).
