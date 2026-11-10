# Flujo de Negocio: Rectificación Documentaria Controlada de Expedientes en B&S

> **Código de Flujo:** `FLUJO-SIT-REC-DOC`  
> **Dominio:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Macro-Proceso:** `HL-140` / Épica `HL-SIT-003` (Búsqueda y Saneamiento E2E)  
> **Historia Asociada:** `HU-SIT-062`  
> **Versión:** 1.0.0 (Docs-as-Code)  

---

## 1. Descripción General del Proceso

El flujo de **Rectificación Documentaria Controlada de Expedientes en Búsqueda y Saneamiento** constituye el canal de excepción y corrección administrativa formal para reemplazar o actualizar archivos sustentatorios (técnicos, legales, de obra, energéticos y de puesta en servicio) que ya fueron previamente aprobados por los evaluadores de Integratel a lo largo de las 8 etapas de B&S (`HL-SIT-003`).

### Principios Fundamentales del Proceso:
1. **Acceso Restringido y Segregación RBAC:** Solo pueden acceder usuarios con permisos específicos de regularización (`Regularizar documentos BYS`), tales como el *Administrador del Sistema*, el *Regularizador de Documentos B&S* o el *Gestor de Despliegue Móvil* (`RN-GLO-002`).
2. **Condición Estricta de Validación Previa:** El módulo opera bajo la regla inviolable de que **únicamente se habilitan controles de sustitución para aquellos documentos cuyo expediente figure en estado formal `Validado`** (`RN-SIT-287`). Si una etapa está pendiente de revisión o fue observada/devuelta, su subsanación debe realizarse por la bandeja transaccional correspondiente y no por este módulo.
3. **Invariabilidad de la Máquina de Estados (Anti-Rollback Involuntario):** La sustitución física de un archivo no altera el estado del requerimiento de alta, no reinicia etapas aprobadas, no revierte fechas de puesta en servicio (`P.E.S.`) ni degrada la situación del Código Único en el inventario activo.
4. **Preservación y Limpieza en Repositorio Cloud:** Al cargarse un nuevo archivo rectificado, el servicio backend persiste el nuevo documento en almacenamiento de objetos (Amazon S3 en target cloud / Huawei Cloud OBS legacy) y purga el archivo obsoleto, actualizando la referencia en la base de datos de forma atómica y transparente.

---

## 2. Diagrama de Flujo E2E: Rectificación Documentaria en B&S

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales
    start_node(["🟢 Inicio: Acceso a Rectificación de Documentos"])
    end_exito(["🔴 Fin: Rectificación Persistida Exitosamente"])
    end_bloqueo(["🔴 Fin: Operación Cancelada o No Autorizada"])

    %% Subgrafos por Rol / Capa
    subgraph UI ["Interfaz de Usuario (Consola de Rectificación Documentaria)"]
        act_ingreso["Acceder a Menú: Búsqueda & Saneamiento > Rectificación de Documentos"]
        act_ingresar_codigo["Ingresar Código de Seguimiento (ej: CSA-TOR-COLO-...)"]
        act_click_buscar["Pulsar Botón BUSCAR"]
        act_render_datos["Visualizar Tarjeta: Datos del Seguimiento<br>(Cód. Seguimiento, Nombre Estación, Etapa Alta, Estado Req. Alta, Fechas)"]
        act_alerta_info["Mostrar Alerta: 'Importante: Solo se muestran opciones para documentos validados'"]
        
        dec_etapa_valida{"¿Etapa Alta y Estado habilitan rectificación?"}
        act_msg_sin_acciones["Mostrar Alerta: 'No hay acciones disponibles para la Etapa Alta actual'"]
        
        act_render_secciones["Renderizar Secciones de Documentos Validados:<br>- Búsqueda: RF<br>- Proyecto: Fotomontaje, Planos, Checklist AP, Póliza<br>- Administrativa: Contrato Ind., Contrato 3ro, Checklist Torrero<br>- Obra: LPE<br>- Energía: Reporte AC, Reporte DC<br>- Implementación: Acta Aceptación, Carta Inicio"]
        
        act_descargar_previo["(Opcional) Pulsar Enlace para Descargar Archivo Previo"]
        act_adjuntar_archivos["Seleccionar Archivo(s) de Reemplazo (Formatos permitidos, 5MB / 20MB)"]
        act_click_guardar["Pulsar Botón GUARDAR"]
        
        act_abrir_modal["Desplegar Diálogo Modal: Confirmar Envío<br>'¿Estás seguro que deseas rectificar los documentos?'"]
        dec_confirmar{"¿Usuario confirma envío?"}
        act_cancelar_modal["Pulsar Cancelar en Modal"]
        act_confirmar_modal["Pulsar Confirmar en Modal"]
        
        act_feedback_exito["Mostrar Toast: 'Datos cargados' y Badges: '¡Se cargó correctamente!'"]
    end

    subgraph Backend ["Servicios Backend (ms-sites-inventory / Cloud Target)"]
        srv_auth{"Validar Token JWT y Permiso<br>Regularizar documentos BYS"}
        srv_buscar["Buscar expediente de candidato por seguimiento_codigo<br>(Cargar estados de validación por etapa)"]
        dec_existe{"¿Candidato existe en base de datos?"}
        srv_error_404["Retornar HTTP 404 Not Found"]
        
        srv_evaluar_bloqueo{"¿Estado es Trunco (7 u 8) o Etapa es Gestión Búsqueda (1)?"}
        srv_retornar_datos["Retornar DTO de seguimiento con estados de validación"]
        
        srv_recibir_archivos["Recibir Multipart Request con archivos de reemplazo"]
        srv_validar_reemplazo{"Por cada archivo recibido:<br>¿El documento original se encuentra en estado 'Validado'?"}
        srv_subir_storage["Subir nuevo archivo a Repositorio Cloud (Amazon S3 / OBS)"]
        srv_eliminar_storage["Eliminar archivo previo de Repositorio Cloud"]
        srv_actualizar_bd["Actualizar referencia de archivo en base de datos"]
        srv_preservar_estado["Preservar Estado de Etapa y Requerimiento sin reinicio"]
        srv_retornar_ok["Retornar HTTP 200 con array de archivos cargados exitosamente"]
    end

    %% Conexiones del Flujo
    start_node --> act_ingreso
    act_ingreso --> srv_auth
    srv_auth -- "Sin Permiso" --> act_bloqueo_permiso["Mostrar: 'Usted no tiene permisos para ver esta sección'"] --> end_bloqueo
    srv_auth -- "Autorizado" --> act_ingresar_codigo
    
    act_ingresar_codigo --> act_click_buscar
    act_click_buscar --> srv_buscar
    srv_buscar --> dec_existe
    dec_existe -- "No Existe" --> srv_error_404 --> act_error_toast["Mostrar Toast: 'No se pudo cargar los datos'"] --> end_bloqueo
    dec_existe -- "Existe" --> srv_evaluar_bloqueo
    
    srv_evaluar_bloqueo -- "Trunco o Búsqueda Preliminar" --> srv_retornar_datos
    srv_evaluar_bloqueo -- "Etapa Posterior Activa" --> srv_retornar_datos
    
    srv_retornar_datos --> act_render_datos
    act_render_datos --> act_alerta_info
    act_alerta_info --> dec_etapa_valida
    
    dec_etapa_valida -- "Estado Trunco o Etapa Búsqueda" --> act_msg_sin_acciones --> end_bloqueo
    dec_etapa_valida -- "Habilitado" --> act_render_secciones
    
    act_render_secciones --> act_descargar_previo
    act_render_secciones --> act_adjuntar_archivos
    act_adjuntar_archivos --> act_click_guardar
    act_click_guardar --> act_abrir_modal
    
    act_abrir_modal --> dec_confirmar
    dec_confirmar -- "Cancelar" --> act_cancelar_modal --> end_bloqueo
    dec_confirmar -- "Confirmar" --> act_confirmar_modal
    
    act_confirmar_modal --> srv_recibir_archivos
    srv_recibir_archivos --> srv_validar_reemplazo
    srv_validar_reemplazo -- "Sí, está Validado" --> srv_subir_storage
    srv_subir_storage --> srv_eliminar_storage
    srv_eliminar_storage --> srv_actualizar_bd
    srv_actualizar_bd --> srv_preservar_estado
    srv_preservar_estado --> srv_retornar_ok
    
    srv_retornar_ok --> act_feedback_exito
    act_feedback_exito --> end_exito
```

---

## 3. Matriz de Documentos Sujetos a Rectificación

| Etapa del Macro-Proceso | Documento Rectificable | Estado Previo Requerido | Formatos Admitidos | Tamaño Máximo | Condición de Despliegue en Pantalla |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Etapa 3: Gestión de Búsqueda** | Documento RF (Estudio FVT/TSS) | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si la evaluación de RF fue aprobada formalmente. |
| **Etapa 4: Gestión de Proyecto** | Archivo para Fotomontaje | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si el Anteproyecto fue aprobado formalmente. |
| **Etapa 4: Gestión de Proyecto** | Archivo de Anteproyecto (Planos) | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si el Anteproyecto fue aprobado formalmente. |
| **Etapa 4: Gestión de Proyecto** | Archivo Checklist AP | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si el Anteproyecto fue aprobado formalmente. |
| **Etapa 4: Gestión de Proyecto** | Póliza de Seguro | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si el Anteproyecto fue aprobado formalmente. |
| **Etapa 5: Gestión Administrativa** | Contrato Individual | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si Saneamiento y Contratos fue aprobado formalmente. |
| **Etapa 5: Gestión Administrativa** | Contrato Tercero | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible si Saneamiento está aprobado **Y** la instalación no es vía pública. |
| **Etapa 5: Gestión Administrativa** | Checklist Torrero | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx, .csv, .zip` | 5 MB | Visible solo si Saneamiento y Contratos fue aprobado formalmente. |
| **Etapa 6: Gestión de Entrega de Obra** | LPE (Licencia / Entrega de Obra) | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx` | 5 MB | Visible solo si Entrega de Obra fue aprobada formalmente. |
| **Etapa 7: Gestión de Energía** | Reporte AC | `Validado` | `.zip, .rar` | 20 MB | Visible si Saneamiento está aprobado **Y** Energía AC está aprobada. |
| **Etapa 7: Gestión de Energía** | Reporte DC | `Validado` | `.zip, .rar` | 20 MB | Visible si Saneamiento está aprobado **Y** Energía DC está aprobada. |
| **Etapa 8: Gestión de Implementación** | Acta Aceptación | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx` | 5 MB | Visible si el Acta de Aceptación fue aprobada formalmente. |
| **Etapa 8: Gestión de Implementación** | Carta de Inicio | `Validado` | `.xlsx, .xls, .pdf, .doc, .docx` | 5 MB | Visible si la Carta de Inicio fue aprobada formalmente. |
