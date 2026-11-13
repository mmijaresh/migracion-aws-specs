---
id: HU-MAS-039
title: "Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX"
epic: "Más Despliegue / Módulo Administrativo (Orden de Compra)"
domain: mas_despliegue
bounded_context: atencion_orden_compra
parent_flow: "FLUJO-MAS-ADM-QUIEBRE-CAPEX"
parent_epic: "HL-134"
prerequisites:
  - "HU-MAS-037"
successor_stories:
  - "HU-MAS-038"
applicable_business_rules:
  - "RN-MAS-004"
  - "RN-MAS-010"
  - "RN-MAS-026"
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-GLO-006"
legacy_reference:
  route: "getBandejaPresuOCCapex"
  permission_db_id: 329
  endpoint: "/reguEviQuiebrePinMasDespliegue"
target_architecture:
  frontend: "Angular 18+ (Reactive Forms / File Uploader Component)"
  backend: "Genesis / Spring Boot 3 (Java 21+) / AWS S3 Integration"
status: Generated
priority: Medium
estimate_story_points: 8.00
last_updated: "2026-11-11"
---

# HU-MAS-039 -- Regularización y Carga de Evidencias Técnicas/Fotográficas en S3 para Solicitudes en Quiebre CAPEX

> **Dominio:** Más Despliegue (`mas_despliegue`)  
> **Subdominio:** Administrativo / Gestión Financiera de Quiebres CAPEX  
> **Microservicio:** `ms-obras-mas-despliegue` (Puerto: `8084`)  
> **Bounded Context:** `atencion_orden_compra`  
> **Flujo Origen:** [`FLUJO-MAS-ADM-QUIEBRE-CAPEX`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)  
> **Ruta Legacy:** `/getBandejaPresuOCCapex` (Permiso DB: `329`) $\rightarrow$ `/reguEviQuiebrePinMasDespliegue`

---

## 1. Resumen Ejecutivo y Alcance

### 1.1 Propósito y Valor de Negocio
La historia de usuario implementa la capacidad de subsanación documental y carga de sustentos probatorios para solicitudes de certificación de **Orden de Compra CAPEX** retenidas en la Bandeja de Quiebres por motivos de incumplimiento documental (motivos 103 *"Sin Evidencias Fotográficas"* y 114 *"Regularización de Evidencias"*). Permite a los Analistas de GETEC y Gestores de Integratel abrir una ventana modal interactiva para cargar el paquete comprimido de informe fotográfico y protocolos técnicos (`.zip` o `.rar`, peso máximo de 10 MB conforme a `RN-GLO-006`), transfiriéndolo de forma segura hacia **Amazon S3** bajo la estructura de claves corporativas (`RN-MAS-026`). Tras la carga exitosa, se activa la marca de evidencia regularizada (`flg_regu_evi_quiebre = 1`), destrabando la solicitud para su posterior dictamen de liberación financiera (`HU-MAS-038`) y certificación contable (`RN-MAS-004`).

### 1.2 Declaración de Usuario (INVEST)
* **Como:** Analista de GETEC o Gestor de Integratel (`ROLE_ANALISTA_GETEC`, `ROLE_GESTOR_INTEGRATEL`).
* **Quiero:** Seleccionar una solicitud de certificación de obra detenida por quiebre documental (motivos 103 o 114) y cargar el paquete comprimido con el informe fotográfico y técnico de pruebas para transferirlo de forma segura hacia Amazon S3.
* **Para:** Subsanar el incumplimiento probatorio del expediente técnico de la obra (`RN-MAS-004`), registrar la trazabilidad inmutable en la bitácora documental (`RN-GLO-001`) y habilitar la solicitud para su posterior liberación presupuestal y certificación contable sin retrasar la liquidación a contratistas (`RN-GLO-002`, `RN-GLO-006`).

---

## 2. Especificación Funcional Nuclear

### 2.1 Actores y Perfilamiento de Seguridad (OAuth2 / ABAC)
* **Roles RBAC Autorizados:**
  * `ROLE_ANALISTA_GETEC`: Revisión y carga de regularización documental.
  * `ROLE_GESTOR_INTEGRATEL`: Carga operativa de expedientes de campo subsanados.
  * `ROLE_ADMIN_FINANCIERO_QUIEBRES`: Supervisión y auditoría documental.
* **Scope OAuth2:** `mas_despliegue:quiebres_capex:regularizar_evidencia`
* **Claims Evaluados (ABAC):**
  * `custom:segmento == "MAS_DESPLIEGUE"`
  * `custom:tipo_financiamiento == "CAPEX"`

### 2.2 Diagrama del Proceso de Negocio

```mermaid
flowchart TD
    subgraph S1 ["1. Disparo de Regularización"]
        start_node(["🟢 Inicio: Clic en icnAccionRegularizarEvi"]) --> check_auth{"¿Scope regularizar_evidencia?"}
        check_auth -- "No" --> err_403["🔴 403 Forbidden"]
        check_auth -- "Sí" --> open_modal["🪟 Abrir Diálogo Modal mdlRegularizarEvidencia"]
        open_modal --> show_summary["📋 Mostrar Detalle: Itemplan, Solicitud y Motivo Quiebre"]
    end

    subgraph S2 ["2. Selección y Validación de Archivo"]
        show_summary --> select_file["📁 Usuario selecciona archivo en fupArchivoEvidencia"]
        select_file --> check_ext{"¿Extensión .zip o .rar?"}
        check_ext -- "No" --> err_ext["⚠️ MSG-MAS-QBR-005: Solo .zip o .rar"]
        check_ext -- "Sí" --> check_size{"¿Tamaño <= 10 MB (RN-GLO-006)?"}
        check_size -- "No" --> err_size["⚠️ MSG-GLO-ERR-006: Supera límite de 10 MB"]
        check_size -- "Sí" --> enable_save["✅ Habilitar btnGuardarEvidencia"]
    end

    subgraph S3 ["3. Transferencia a S3 y Persistencia"]
        enable_save --> click_save["👆 Clic en btnGuardarEvidencia"]
        click_save --> show_spn["⏳ Activar spnCargaEvidencia"]
        show_spn --> upload_s3["☁️ Transferir archivo a Amazon S3 (RN-MAS-026)"]
        upload_s3 --> save_db["📝 Registrar en siom_obra_evidencias y flg_regu_evi_quiebre = 1"]
        save_db --> log_audit["🔒 Registrar Auditoría en log_auditoria_transaccional (RN-GLO-001)"]
        log_audit --> show_toast["🔔 Notificación MSG-MAS-SUC-039: Regularización Exitosa"]
        show_toast --> refresh_grid["🔄 Actualizar Grilla y Habilitar icnAccionLiberar"]
        refresh_grid --> end_node(["🔴 Fin: Evidencias Regularizadas en Quiebre"])
        err_403 --> end_node
        err_ext --> select_file
        err_size --> select_file
    end
```

### 2.3 Reglas de Negocio Vinculadas (SSOT)
* **`RN-MAS-004` (Requisitos Integrales de Liquidación de Obra):** Toda certificación exige respaldo fotográfico y técnico de pruebas verificadas para validar la conformidad física.
* **`RN-MAS-010` (Imputación Condicional y Excluyente OPEX vs CAPEX):** La regularización aplica estrictamente a obras y solicitudes de inversión CAPEX.
* **`RN-MAS-026` (Estándar de Almacenamiento y Nomenclatura en S3):** El archivo transferido se cataloga bajo el prefijo del Itemplan en el bucket S3 corporativo, registrando la ruta en `siom_obra_evidencias`.
* **`RN-GLO-006` (Estándar de Archivos y Límites de Carga):** Restringe las extensiones exclusivamente a `.zip` y `.rar` con un peso máximo individual no superior a **10 MB**.
* **`RN-GLO-001` y `RN-GLO-002`:** Trazabilidad inmutable de la carga y protección RBAC/JWT.

---

## 3. Escenarios de Aceptación (BDD / Gherkin)

### Escenario 1: Carga Exitosa de Expediente Comprimido en S3 (Happy Path)
* **Dado que** una solicitud de certificación de la obra `"2601004589"` está detenida por quiebre documental (motivo 103 o 114),
* **Y** el analista con scope `mas_despliegue:quiebres_capex:regularizar_evidencia` abre el modal `mdlRegularizarEvidencia`,
* **Cuando** selecciona un archivo válido `"informe_pruebas_obra.zip"` de tamaño 4.5 MB en `fupArchivoEvidencia`,
* **Y** presiona el botón `btnGuardarEvidencia`,
* **Entonces** el sistema transfiere el archivo hacia el bucket seguro de Amazon S3,
* **Y** registra la referencia documental en la base de datos,
* **Y** actualiza la bandera `flg_regu_evi_quiebre = 1` en el plan de obra,
* **Y** cierra el modal mostrando el toast `"El archivo de evidencias para la obra 2601004589 fue transferido y regularizado exitosamente."` (`MSG-MAS-SUC-039`),
* **Y** habilita la acción de liberación presupuestal `icnAccionLiberar` en la grilla.

### Escenario 2: Rechazo por Formato No Permitido
* **Dado que** el operador intenta subir un archivo en formato `.pdf` o `.exe`,
* **Cuando** el control evalúa la extensión del archivo seleccionado,
* **Entonces** el sistema bloquea de inmediato la carga en el cliente,
* **Y** muestra la alerta `"Solo puede cargar archivos de tipo .zip!!"` (`MSG-MAS-QBR-005`),
* **Y** mantiene deshabilitado el botón `btnGuardarEvidencia`.

### Escenario 3: Rechazo por Exceder Límite de Peso de 10 MB
* **Dado que** el usuario selecciona un archivo comprimido `.zip` cuyo peso es de 14.2 MB,
* **Cuando** el control reactivo valida el peso del archivo,
* **Entonces** el sistema aplica la regla `RN-GLO-006`,
* **Y** despliega la advertencia `"El archivo seleccionado supera el límite máximo permitido de 10 MB."` (`MSG-GLO-ERR-006`),
* **Y** bloquea el envío transaccional.

---

## 4. Arquitectura y Diseño Técnico

### 4.1 Contrato de API REST (OpenAPI 3.0 Multipart)
* **POST `/api/v1/mas-despliegue/orden-compra/capex/quiebre/evidencia`:**
  * **Headers:** `Authorization: Bearer <JWT>`, `Content-Type: multipart/form-data`
  * **Form Data Parameters:**
    * `itemplan` (string, required): Código de obra (10 dígitos).
    * `codigoSolicitud` (string, required): Código único de la solicitud de compra.
    * `file` (binary, required): Archivo comprimido (`.zip` o `.rar`, máx. 10 MB).
  * **Respuestas:**
    * `200 OK`: `RegularizarEvidenciaResponse` confirmando subida y regularización.
    * `400 BAD_REQUEST`: Extensión no válida (`MSG-MAS-QBR-005`) o peso excesivo (`MSG-GLO-ERR-006`).
    * `403 FORBIDDEN`: Falta de scope `mas_despliegue:quiebres_capex:regularizar_evidencia`.
    * `502 BAD_GATEWAY`: Error de transferencia hacia el bucket de Amazon S3 (`MSG-MAS-QBR-010`).

### 4.2 Persistencia en Amazon Aurora PostgreSQL y Estructura S3
* **Actualización en `planobra`:**
  ```sql
  UPDATE planobra
  SET flg_regu_evi_quiebre = 1,
      fecha_regu_evi_quiebre = CURRENT_TIMESTAMP,
      usuario_regu_evi_quiebre = :usuario
  WHERE itemplan = :itemplan;
  ```
* **Registro de Evidencia en `siom_obra_evidencias`:**
  ```sql
  INSERT INTO siom_obra_evidencias (
      itemplan, nombre_archivo, s3_bucket, s3_key, tipo_evidencia,
      tamanio_bytes, mime_type, usuario_subida, fecha_subida
  ) VALUES (
      :itemplan, :nombreArchivo, :s3Bucket, :s3Key, 'INFORME_REGULARIZACION_QUIEBRE',
      :tamanioBytes, :mimeType, :usuario, CURRENT_TIMESTAMP
  );
  ```

---

## 5. Trazabilidad, Dependencias y Matriz de Impacto

### 5.1 Enlaces de Trazabilidad
* **Borrador de Entrada:** [`04_borradores/HU-MAS-039/HU-MAS-039-input.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/04_borradores/HU-MAS-039/HU-MAS-039-input.md)
* **Especificación Funcional Detallada:** [`05_historias/HU-MAS-039/HU-MAS-039-funcional.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-039/HU-MAS-039-funcional.md)
* **Visor Funcional Interactivo:** [`05_historias/HU-MAS-039/HU-MAS-039-funcional.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-039/HU-MAS-039-funcional.html)
* **Especificación Técnica Detallada:** [`05_historias/HU-MAS-039/HU-MAS-039-tecnica.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-039/HU-MAS-039-tecnica.md)
* **Visor Técnico Interactivo:** [`05_historias/HU-MAS-039/HU-MAS-039-tecnica.html`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/05_historias/HU-MAS-039/HU-MAS-039-tecnica.html)
* **Flujo Maestro:** [`02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/flujos/mas_despliegue/administrativo/bandeja_quiebres_capex.md)
* **Matriz de Operaciones:** Fila 40 de [`02_contexto/matrices/matriz_mas_despliegue.csv`](file:///c:/Users/Felix%20Chavarry/OneDrive/Desktop/GESOSIS/migracion-aws-specs/02_contexto/matrices/matriz_mas_despliegue.csv)

