# Flujo de Negocio: Gestión de Implementación (B&S Fase 8)

> **Código de Flujo:** `FLUJO-SIT-GES-IMP`  
> **Dominio:** `sites_inventory` (Sites Inventory / Búsqueda y Saneamiento)  
> **Macro-Proceso:** `HL-140` / Épica `HL-SIT-003` (Búsqueda y Saneamiento E2E)  
> **Historias Asociadas:** `HU-SIT-057`, `HU-SIT-058`, `HU-SIT-059`  
> **Versión:** 1.0.0 (Docs-as-Code)  

---

## 1. Descripción General del Proceso

La **Gestión de Implementación (Fase 8)** representa la etapa culminante y de puesta en servicio del ciclo de vida de **Búsqueda y Saneamiento (`B&S`)**. Se activa de manera obligatoria una vez que el candidato de sitio ha obtenido la certificación física de la obra civil mediante Entrega de Obra / LPE (`HU-SIT-054`) y la certificación concurrente de suministro eléctrico en Corriente Alterna (AC) y Corriente Continua (DC) (`HU-SIT-055`, `HU-SIT-056`).

El módulo se compone de tres sub-etapas secuenciales y gobernadas por candados de negocio bloqueantes:

1. **Sub-etapa 8.1: Registro y Validación de Acta de Aceptación (`HU-SIT-057`):**  
   La Empresa Colaboradora (`Torrero` o `Contratista`) registra la `Fecha de Acta de Aceptación` y adjunta el documento sustentatorio correspondiente (`.pdf, .doc, .docx, .xls, .xlsx`, máx. 10 MB). El Gestor de Implementación de Integratel evalúa el expediente disponiendo de tres decisiones resolutivas: **Aprobar (`Validado`)**, **Observar (`Devuelto`)** registrando motivo obligatorio en bitácora para subsanación, o **Rechazar (`Trunco en Implementación`)** con fecha y motivo de trunco. La aprobación formal del Acta de Aceptación actúa como **candado operativo mandatorio** (`RN-SIT-274`) para desbloquear la siguiente sub-etapa.
2. **Sub-etapa 8.2: Registro de Carta de Inicio, Periodo de Gracia y Vinculación de Item Plan (`HU-SIT-058`):**  
   Una vez aprobada el Acta de Aceptación, la Empresa Colaboradora registra la `Fecha de Carta de Inicio`, asigna el Gestor de Implementación responsable y carga el archivo sustentatorio. Según la parametrización contractual de instalación de equipos por torrero, captura la `Fecha de Inicio de Instalación` o vincula el código de `Item Plan` de obras, computando automáticamente la fecha de inicio de pago de renta predial sumando los días de gracia pactados.
3. **Sub-etapa 8.3: Validación de Carta de Inicio, Fecha P.E.S. y Activación Operativa (`HU-SIT-059`):**  
   El Gestor de Implementación evalúa el expediente final de Carta de Inicio: puede **Observar (`Devuelto`)**, **Truncar (`Trunco en Implementación`)** o **Aprobar (`Validado`)**, exigiendo para la aprobación el ingreso mandatorio de la **Fecha de Puesta en Servicio (`P.E.S.`)**. Al aprobarse con fecha P.E.S., el requerimiento alcanza el estado terminal **`Finalizado Implementación`** y el Código Único en el maestro de inventario conmuta automáticamente a **`Activo` y `Operativo`** (`RN-SIT-023`), habilitando además la gestión del código financiero SAP Real State (IFRS16).

---

## 2. Diagrama de Flujo E2E: Gestión de Implementación

```mermaid
flowchart TD
    %% Nodos Iniciales y Finales
    start_node(["🟢 Inicio: Candidato con LPE y Energías AC/DC Validadas"])
    end_operativo(["🔴 Fin: Sitio Activo y Operativo en Inventario (P.E.S. Registrada)"])
    end_trunco(["🛑 Fin: Requerimiento Trunco en Implementación"])

    %% Subgrafos por Actor / Swimlane
    subgraph EECC ["Empresa Colaboradora (Torrero / Contratista)"]
        %% Fase 8.1: Acta de Aceptación
        act_ingreso_bandeja["Acceder a Gestión de Implementación<br>(Sub-pestaña Registro de Acta de Aceptación)"]
        act_click_atender["Pulsar Atender AC / Registro<br>(Abre Drawer Lateral)"]
        act_captura_acta["Capturar Fecha Acta de Aceptación<br>y Adjuntar Archivo Sustentatorio (máx. 10MB)"]
        act_guardar_acta["Pulsar GUARDAR Acta<br>(Conmuta a Pendiente Validación)"]
        act_revisar_obs["Consultar Panel de Observaciones<br>y Subsanar Acta de Aceptación"]
        act_subsanar_acta["Reemplazar Archivo / Modificar Fecha<br>y Reenviar a Validación"]

        %% Fase 8.2: Carta de Inicio
        act_ingreso_carta["Acceder a Sub-pestaña<br>REGISTRO DE CARTA DE INICIO"]
        act_click_atender_carta["Pulsar Atender / Registro de Carta de Inicio<br>(Abre Drawer Lateral)"]
        dec_tipo_instalacion{"¿Quién instala<br>equipos activos?<br>(valida_renta)"}
        act_captura_fecha_inst["Capturar Fecha Inicio de Instalación<br>(Obligatorio para Torrero)"]
        act_captura_item_plan["Capturar o Vincular Item Plan<br>(Formato 99-9999999999 / +Despliegue)"]
        act_datos_carta["Seleccionar Gestor de Implementación,<br>Capturar Fecha Carta de Inicio,<br>Ingresar Días de Gracia (Infra y Piso)<br>y Adjuntar Carta de Inicio (máx. 10MB)"]
        act_guardar_carta["Pulsar GUARDAR Carta de Inicio<br>(Dispara Cálculos Financieros)"]
        act_revisar_obs_carta["Consultar Panel de Observaciones<br>y Subsanar Carta de Inicio"]
        act_subsanar_carta["Subsanar Datos / Reemplazar Archivo<br>y Reenviar Carta de Inicio"]
    end

    subgraph TDP_VALIDACION ["Gestor de Implementación Integratel"]
        %% Validación 8.1
        act_bandeja_val["Acceder a Bandeja de Validación<br>(Sub-pestaña Validación de Acta de Aceptación)"]
        act_ver_detalle["Consultar Ver Detalle Acta<br>(Inspeccionar Fecha y Descargar Archivo)"]
        dec_eval_acta{"¿Dictamen sobre<br>Acta de Aceptación?"}
        act_aprobar_acta["Aprobar Acta de Aceptación<br>(Modal Confirmación -> Validado)"]
        act_observar_acta["Observar Acta de Aceptación<br>(Registrar Observación -> Devuelto)"]
        act_truncar_acta["Truncar Acta de Aceptación<br>(Fecha y Motivo -> Trunco en Implementación)"]

        %% Validación 8.3
        act_bandeja_val_carta["Acceder a Bandeja de Validación<br>(Sub-pestaña Validación Carta de Inicio)"]
        act_ver_detalle_carta["Consultar Ver Detalle Carta<br>(Inspeccionar Fechas, Días de Gracia y Archivo)"]
        dec_eval_carta{"¿Dictamen sobre<br>Carta de Inicio?"}
        act_observar_carta["Observar Carta de Inicio<br>(Registrar Observación -> Devuelto)"]
        act_truncar_carta["Truncar Carta de Inicio<br>(Fecha y Motivo -> Trunco en Implementación)"]
        act_aprobar_carta["Aprobar Carta de Inicio<br>y Registrar Obligatoriamente Fecha P.E.S."]
        act_registro_sap["Registrar Código SAP Real State<br>(IFRS16 / Inactivo As-Is)"]
    end

    subgraph SISTEMA ["Sistema / Motor Transaccional de Workflow"]
        st_en_proceso_imp["🏷️ Estado Req. Alta: En Proceso de Implementación<br>Etapa: Gestión de Implementación (id_etapa = 5)"]
        st_pendiente_val["🏷️ Estado Validación Acta: Pendiente Validación<br>(Semáforo Ámbar / id_estado_val = 1)"]
        st_devuelto["🏷️ Estado Validación Acta: Devuelto<br>(Semáforo Índigo / id_estado_val = 3)"]
        st_validado["🏷️ Estado Validación Acta: Validado<br>(Semáforo Teal / id_estado_val = 2)"]
        gate_candado_carta{"¿Acta de Aceptación<br>Validada?<br>(RN-SIT-274)"}

        %% Sistema Fase 8.2
        st_calculo_gracia["⚙️ Computar Fechas de Inicio de Pago:<br>Fecha Pago = Fecha Carta + Días Gracia<br>(Infraestructura y Piso - RN-SIT-279)"]
        st_actualizar_inventario["🏷️ Inventario Códigos Únicos:<br>Estado = Activo (1)<br>Operatividad = Inoperativo (0) (RN-SIT-280)"]
        st_pendiente_val_carta["🏷️ Estado Validación Carta: Pendiente Validación<br>(Semáforo Ámbar / id_estado_val = 1)"]
        st_devuelto_carta["🏷️ Estado Validación Carta: Devuelto<br>(Semáforo Índigo / id_estado_val = 3)"]

        st_trunco_db["🏷️ Estado Req. Alta: Trunco en Implementación (id_estado = 8)<br>Código Único: Activo / Inoperativo (RN-SIT-275)"]
        st_finalizado_db["🏷️ Estado Req. Alta: Finalizado Implementación (id_estado = 6)<br>Código Único: Activo / Operativo (RN-SIT-023)"]
    end

    %% Secuencia E2E - Fase 8.1
    start_node --> st_en_proceso_imp
    st_en_proceso_imp --> act_ingreso_bandeja
    act_ingreso_bandeja --> act_click_atender
    act_click_atender --> act_captura_acta
    act_captura_acta --> act_guardar_acta
    act_guardar_acta --> st_pendiente_val

    st_pendiente_val --> act_bandeja_val
    act_bandeja_val --> act_ver_detalle
    act_ver_detalle --> dec_eval_acta

    %% Decisiones del Gestor en Acta
    dec_eval_acta -->|Observar| act_observar_acta
    dec_eval_acta -->|Truncar| act_truncar_acta
    dec_eval_acta -->|Aprobar| act_aprobar_acta

    %% Camino Alternativo: Observar Acta
    act_observar_acta --> st_devuelto
    st_devuelto --> act_revisar_obs
    act_revisar_obs --> act_subsanar_acta
    act_subsanar_acta --> st_pendiente_val

    %% Camino de Excepción: Truncar
    act_truncar_acta --> st_trunco_db
    st_trunco_db --> end_trunco

    %% Camino Feliz Acta -> Candado hacia Carta de Inicio
    act_aprobar_acta --> st_validado
    st_validado --> gate_candado_carta
    gate_candado_carta -->|No: Bloqueado| act_captura_acta
    gate_candado_carta -->|Sí: Desbloqueado| act_ingreso_carta

    %% Secuencia E2E - Fase 8.2: Carta de Inicio
    act_ingreso_carta --> act_click_atender_carta
    act_click_atender_carta --> dec_tipo_instalacion
    dec_tipo_instalacion -->|"Torrero instala equipos<br>(instalacion_equipostorrero = true)"| act_captura_fecha_inst
    dec_tipo_instalacion -->|"TDP / +Despliegue instala<br>(instalacion_equipostorrero = false)"| act_captura_item_plan

    act_captura_fecha_inst --> act_datos_carta
    act_captura_item_plan --> act_datos_carta
    act_datos_carta --> act_guardar_carta

    act_guardar_carta --> st_calculo_gracia
    st_calculo_gracia --> st_actualizar_inventario
    st_actualizar_inventario --> st_pendiente_val_carta

    %% Secuencia E2E - Fase 8.3: Validación Carta de Inicio
    st_pendiente_val_carta --> act_bandeja_val_carta
    act_bandeja_val_carta --> act_ver_detalle_carta
    act_ver_detalle_carta --> dec_eval_carta

    dec_eval_carta -->|Observar| act_observar_carta
    dec_eval_carta -->|Truncar| act_truncar_carta
    dec_eval_carta -->|Aprobar| act_aprobar_carta

    %% Observar Carta
    act_observar_carta --> st_devuelto_carta
    st_devuelto_carta --> act_revisar_obs_carta
    act_revisar_obs_carta --> act_subsanar_carta
    act_subsanar_carta --> st_pendiente_val_carta

    %% Truncar Carta
    act_truncar_carta --> st_trunco_db

    %% Aprobar Carta con P.E.S. -> Finalizado
    act_aprobar_carta --> st_finalizado_db
    st_finalizado_db --> end_operativo
    st_finalizado_db -.->|"Latente / Inactivo As-Is"| act_registro_sap
    act_registro_sap -.-> end_operativo
```

---

## 3. Matriz de Fases y Sub-etapas de Gestión de Implementación

| Sub-etapa | Código HU | Actor Responsable | Entradas Mandatorias | Actividades Clave | Salidas / Entregables | Estado Resultante |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **8.1 Acta de Aceptación** | `HU-SIT-057` | Torrero / Contratista & Gestor Implementación | Requerimiento en `En Proceso de Implementación`, LPE y Energías AC/DC aprobadas. | Carga de `Fecha Acta de Aceptación` y archivo sustentatorio (`.pdf, .doc, .docx, .xls, .xlsx`, máx. 10MB). Evaluación tripartita: Aprobar, Observar, Truncar. | Acta de Aceptación certificada. Candado operativo liberado para Carta de Inicio. | Validación: `Validado` (`RN-SIT-272`, `RN-SIT-273`). Excepción: `Trunco en Implementación` (`RN-SIT-275`). |
| **8.2 Carta de Inicio** | `HU-SIT-058` | Torrero / Contratista | Acta de Aceptación en estado `Validado`. | Carga de `Fecha Carta de Inicio`, Gestor responsable, documento adjunto, `Fecha Inicio Instalación` o código de `Item Plan`. Cálculo de inicio de pago de renta por periodo de gracia. | Carta de Inicio registrada. Fechas contractuales calculadas. | Validación: `Pendiente Validación`. Requerimiento: `En Proceso de Implementación`. |
| **8.3 P.E.S. y Cierre** | `HU-SIT-059` | Gestor Implementación & Analista SAP | Carta de Inicio registrada. | Evaluación de Carta de Inicio. Registro obligatorio de `Fecha P.E.S.`. Registro y exportación de código `SAP Real State` (IFRS16). | Conmutación del Código Único a `Activo` y `Operativo`. Habilitación de pago de rentas prediales. | Requerimiento: **`Finalizado Implementación`** (`RN-SIT-023`). Inventario: `Activo / Operativo`. |

---

## 4. Reglas de Negocio del Flujo de Implementación

1. **Precondición Concurrente de Entrada (`RN-SIT-022`, `RN-SIT-270`):**  
   Ningún candidato puede ingresar a la Etapa 8 de Gestión de Implementación sin que la Etapa 6 (Entrega de Obra - LPE) y la Etapa 7 (Gestión de Energía - AC y DC) se encuentren formal y simultáneamente en estado `Validado`.
2. **Candado Bloqueante de Acta de Aceptación (`RN-SIT-274`):**  
   La aprobación formal del Acta de Aceptación es requisito indispensable para habilitar el registro de la Carta de Inicio. Cualquier intento de registro previo es bloqueado por el sistema.
3. **Condicionalidad Excluyente en Carta de Inicio (`RN-SIT-278`):**  
   Según el indicador de instalación de equipos por torrero pactado en Saneamiento (`instalacion_equipostorrero`), el formulario exige `Fecha inicio de instalación` (si Torrero instala) o el código de `Item Plan` en formato `99-9999999999` (si TDP / +Despliegue instala).
4. **Cálculo de Inicio de Pago de Renta por Periodo de Gracia (`RN-SIT-279`):**  
   El sistema suma automáticamente los días de gracia pactados (Infraestructura y Piso) a la Fecha de Carta de Inicio para establecer las fechas oficiales de devengo/pago contractual.
5. **Transición a Activo e Inoperativo en Inventario (`RN-SIT-280`):**  
   Al guardar la Carta de Inicio, el Código Único en el inventario general conmuta a `Activo` (1) e `Inoperativo` (0), indicando que la infraestructura física está lista pero el sitio aún no irradia servicio comercial.
6. **Manejo de Truncado en Implementación (`RN-SIT-275`):**  
   Si el Gestor de Implementación determina la inviabilidad durante esta etapa (Acta de Aceptación o Carta de Inicio), el requerimiento transiciona a `Trunco en Implementación` (`id_estado_reqalta = 8`). A diferencia del truncado en B&S, el Código Único creado en inventario permanece en estado `Activo` (1) e `Inoperativo` (0) con su respectiva `fecha_trunco` registrada.
7. **Activación Operativa en Inventario (`RN-SIT-020`, `RN-SIT-023`):**  
   El Código Único de la estación celular únicamente conmuta a `Operativo` (1) tras la aprobación final de la Carta de Inicio con registro mandatorio de la Fecha de Puesta en Servicio (`P.E.S.`).

