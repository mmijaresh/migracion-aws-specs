---
id: HU-FIJ-251
title: "Especificación Funcional: Tablero Read-Only y Exportación de Auditoría Económica PIN"
epic: "HL-133"
domain: fija
bounded_context: planta_interna
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-FIJ-017
status: Validado_Funcional
priority: Medium
last_updated: 2026-11-11
---

# Especificación Funcional: HU-FIJ-251 — Tablero Read-Only y Exportación de Auditoría Económica PIN

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Integratel (TDP) u Operador de Empresa Colaboradora (EECC) autorizado con perfil técnico oficial (perfiles autorizados con Permiso DB ID 65: `DESPLIEGUE_REDES_GESTOR` [ID 110], `DESPLIEGUE_REDES_JEFE` [ID 119], `TERRITORIO_INGENIERIA_CONTRATAS` [ID 127], `DESPLIEGUE_SOPORTE` [ID 106], `TI_SOPORTE` [ID 149], scope `fija:ptr_pendiente_pin:read`).
* **Quiero:** Disponer de un tablero estrictamente inmutable de solo lectura (sin hipervínculos de navegación en el código de Itemplan ni botones de mutación en las filas de la tabla), maximizar la grilla en modo pantalla completa, imprimir reportes tabulares limpios y exportar el universo completo de órdenes filtradas a formatos Excel (.xlsx) y CSV texto plano.
* **Para:** Garantizar la inalterabilidad de los expedientes durante auditorías de control interno y comités de obra, y facilitar la conciliación contable y económica fuera de línea entre Integratel y las contratistas colaboradoras, preservando el aislamiento territorial de datos de las EECC.

---

## 2. Necesidad de Negocio y Matriz de Componentes UI

La Bandeja de PTR Interna Pendiente (`/bandPendientes`) centraliza el universo de Peticiones de Trabajo (PTR) de Planta Interna que se encuentran en fase de ejecución física activa en salas técnicas y centrales MDF (`FL-FIJ-RT-BANDPENDIENTES`). Durante esta etapa, gestores de Integratel y auditores de control de gestión deben fiscalizar los importes valorizados de materiales (`COSTO MAT`), mano de obra (`COSTO MO`) y totales consolidados asociados a cada Itemplan.

Para cumplir con las normas de gobernanza corporativa, este tablero debe operar bajo un régimen de **estricta inmutabilidad y solo lectura (Read-Only)**. En el sistema legacy existían riesgos de navegación accidental o intentos indebidos de alteración durante las sesiones de revisión. Asimismo, las conciliaciones financieras periódicas entre Integratel y las Empresas Colaboradoras (EECC) requieren extraer el universo íntegro de órdenes en ejecución para su procesamiento analítico fuera de línea en hojas de cálculo y modelos estadísticos.

La presente historia de usuario dota a la consola de herramientas utilitarias de alta productividad:
1. **Blindaje Read-Only Inmutable:** La tabla de 11 columnas carece por diseño de botones de acción por fila y muestra el identificador de Itemplan en formato de texto plano inmutable, eliminando cualquier hipervínculo o desvío de navegación.
2. **Modo Pantalla Completa:** Facilita la auditoría presencial y virtual en salas de control o proyectores, expandiendo la grilla para visualizar simultáneamente todas las columnas técnicas y financieras.
3. **Impresión Tabular Limpia:** Genera un diseño depurado para minutas de reunión, firmas físicas o exportación a PDF sin elementos distractores de la interfaz web.
4. **Exportación Masiva Multiformato (Excel .xlsx y CSV):** Permite descargar el universo filtrado completo preservando la exactitud de los importes decimales monetarios y delimitando estrictamente el alcance de datos para contratistas mediante aislamiento territorial.

### 2.1 Delimitación de Alcance y Desacoplamiento (SSOT)
* **Dentro del Alcance:**
  * Modo Pantalla Completa (`btnPantallaCompleta` / `btnFullscreen`): Maximización reactiva de la grilla mediante la API nativa Fullscreen del navegador.
  * Impresión Limpia (`btnImprimir` / `btnImpr`): Estilos de medios `@media print` para generar vistas tabulares sin barras de navegación, filtros ni botones.
  * Exportación Masiva a Excel (`btnExportarExcel`): Generación y descarga de archivo `.xlsx` estructurado con 11 columnas, respetando los filtros activos y formateando importes monetarios.
  * Exportación a CSV Texto Plano (`btnExportarCsv`): Generación y descarga de archivo `.csv` codificado en UTF-8 con BOM para herramientas analíticas externas.
  * Aislamiento Territorial por EECC: Para perfiles de contrata (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]), tanto la vista tabular como los reportes descargados filtran de forma inmutable únicamente las órdenes asignadas a su razón social (`RN-FIJ-017`).
  * Indicador de progreso visual (`spnExportacionReporte`) y confirmación flotante (`tstNotificacionDescarga`).
* **Fuera del Alcance:**
  * Acciones transaccionales de mutación: No existen botones de aprobación, rechazo, anulación ni edición en la grilla.
  * Procesos de cotización previa o validación posterior: Dichos circuitos se gobiernan en sus bandejas respectivas (`bandeja_cotizacion_pin.md`, `bandeja_validacion_pin.md`).

### 2.2 Disposición Visual de la Consola Read-Only y Controles Utilitarios (Wireframe Conceptual Markdown)

```text
+-----------------------------------------------------------------------------------------------------------------------+
| BANDEJA PTR INTERNA PENDIENTE (PLANTA INTERNA)                                                                        |
+-----------------------------------------------------------------------------------------------------------------------+
| FILTROS: [ Proyecto: TODOS (v) ]  [ Subproyecto: OBRAS 020 CAPEX C.T. (v) ]  [ Itemplan: ____________ ]  [ Consultar ]|
+-----------------------------------------------------------------------------------------------------------------------+
| HERRAMIENTAS UTILITARIAS:                                                                                             |
|                                       [ [ ] Pantalla Completa ]  [ (P) Imprimir ]  [ (X) Excel ]  [ (,) CSV ]         |
|                                       (#btnPantallaCompleta)     (#btnImprimir)    (#btnExportarExcel) (#btnExportarCsv)|
+-----------------------------------------------------------------------------------------------------------------------+
| BUSCAR: [ Buscar en registros...              ]                   MOSTRANDO: 15 Registros por página                  |
+-----------------------------------------------------------------------------------------------------------------------+
| ITEMPLAN     | PTR            | SUBPROYECTO    | MDF/NODO   | ZONAL | EECC     | FEC. EJEC. | COSTO MAT | COSTO MO | TOTAL    | ESTADO |
|--------------|----------------|----------------|------------|-------|----------|------------|-----------|----------|----------|--------|
| 26-6993469121| 2026-0610000001| OBRAS 020 CAPEX| CUYA-YAURI | CUZCO | LARI     | 2026-11-20 |   1,250.00|  2,400.00|  3,650.00|      1 |
| 26-7881234567| 2026-0610000002| MICROONDAS CAP | CA-CALLAO  | LIMA  | DOMINION | 2026-11-25 |     850.50|  1,120.00|  1,970.50|      1 |
| 26-8994567890| 2026-0610000003| ADECUACIONES V | ICPI-PISCO | ICA   | LARI     | 2026-12-05 |   3,100.00|  4,500.00|  7,600.00|      1 |
+-----------------------------------------------------------------------------------------------------------------------+
| (Texto Plano)| (Texto Plano)  | (Texto Plano)  | (MDF/NODO) | (Zonal)|(Contrata)|(Prevista)  | (Moneda)  | (Moneda) | (Suma)   | (Num.) |
| [!] CERO HIPERVÍNCULOS EN TABLA                [!] CERO BOTONES DE ACCIÓN POR FILA (INMUTABLE)                        |
+-----------------------------------------------------------------------------------------------------------------------+
| PAGINACIÓN: [ Anterior ]  (1)  2  3  4  5  [ Siguiente ]                        TOTAL REGISTROS FILTRADOS: 45         |
+-----------------------------------------------------------------------------------------------------------------------+
```

### 2.3 Matriz Exhaustiva de Componentes UI y Controles de Pantalla (Estándar Java/.NET)

| Identificador UI | Cabecera / Elemento | Tipo de Control | ¿Oblig.? | Función Operativa y Evento Disparador | Comportamiento y Validación Reactiva (Angular 18+) |
|---|---|---|:---:|---|---|
| `btnPantallaCompleta` | `Pantalla Completa` | Botón Utilitario | No | Maximiza la vista de la grilla en el monitor (`onClick`). | Solicita el modo pantalla completa al navegador ocultando menú lateral y cabecera global. Al pulsar nuevamente, restaura la vista estándar y conmuta el ícono a contraer. |
| `btnImprimir` | `Imprimir` | Botón Utilitario | No | Invoca el diálogo de impresión del sistema operativo (`onClick`). | Dispara `window.print()` aplicando estilos CSS `@media print` que suprimen barras de navegación, filtros y botones utilitarios, imprimiendo únicamente la tabla limpia con cabecera corporativa. |
| `btnExportarExcel` | `Exportar Excel` | Botón Utilitario | No | Descarga el archivo estructurado en formato Microsoft Excel `.xlsx` (`onClick`). | Invoca el servicio de exportación con formato `xlsx`. Despliega `spnExportacionReporte` durante la transferencia y emite `tstNotificacionDescarga` al completarse la descarga binaria. |
| `btnExportarCsv` | `Exportar CSV` | Botón Utilitario | No | Descarga el reporte tabular en texto plano delimitado por comas `.csv` (`onClick`). | Invoca el servicio de exportación con formato `csv` en codificación UTF-8 con BOM. No trunca caracteres ni valores numéricos. |
| `spnExportacionReporte` | Spinner Descarga | Indicador Visual | No | Señaliza el proceso de compilación y descarga del reporte. | Se muestra activo junto a los botones de exportación mientras el navegador recibe el flujo de datos desde el servicio. |
| `tstNotificacionDescarga` | Toast Confirmación | Notificación Flotante | Sí | Informa al usuario la culminación exitosa de la exportación. | Despliega alerta emergente confirmando que el archivo ha sido generado y descargado conforme en el equipo local. |
| `txtItemplanTextoPlano` | `ITEMPLAN` | Etiqueta de Tabla | Sí | Visualización del código identificador de la obra en texto plano inmutable. | Renderizado estrictamente como texto plano sin etiquetas de hipervínculo ni estilos de cursor de puntero, garantizando la inmutabilidad de la vista durante auditorías (`RN-FIJ-017`). |
| `lblCostoMateriales` | `COSTO MAT` | Etiqueta Numérica | Sí | Despliegue del acumulado valorizado de materiales de la PTR. | Formateado en moneda nacional con dos decimales (`PEN #,##0.00`). |
| `lblCostoManoObra` | `COSTO MO` | Etiqueta Numérica | Sí | Despliegue del acumulado valorizado de mano de obra de la PTR. | Formateado en moneda nacional con dos decimales (`PEN #,##0.00`). |
| `lblCostoTotal` | `TOTAL` | Etiqueta Numérica | Sí | Despliegue del costo total consolidado de la orden. | Formateado en moneda nacional (`PEN #,##0.00`). Cumple matemáticamente: $\text{TOTAL} = \text{COSTO MAT} + \text{COSTO MO}$. |
| `lblEstadoId` | `ESTADO` | Etiqueta Numérica | Sí | Despliegue del identificador numérico interno del subestado de la PTR. | Muestra el valor numérico (ej. `1`) correspondiente a una PTR activa en obras con estado `EN OBRA`. |

---

## 3. Reglas de Negocio Oficiales y Mensajería

### 3.1 Catálogo Oficial de Reglas Aplicables

* **`RN-GLO-001` (Control de Acceso RBAC y Scope de Autorización):**
  * El acceso a la Bandeja de PTR Interna Pendiente y a los utilitarios de exportación exige contar con el **Permiso DB ID `65` (`Bandeja Pendiente PIN`)** y el scope OAuth2 `fija:ptr_pendiente_pin:read`.
  * Perfiles autorizados: `DESPLIEGUE_REDES_GESTOR` (110), `DESPLIEGUE_REDES_JEFE` (119), `TERRITORIO_INGENIERIA_CONTRATAS` (127), `DESPLIEGUE_SOPORTE` (106) y `TI_SOPORTE` (149). Cualquier sesión sin este permiso es bloqueada con la notificación `MSG-FIJ-742`.
* **`RN-GLO-002` (Trazabilidad y Auditoría Pasiva de Exportación):**
  * Toda descarga de información masiva (vía Excel o CSV) registra una estampa de auditoría pasiva en los logs del sistema, capturando: usuario solicitante, fecha y hora en tiempo universal coordinado, dirección IP de origen, formato solicitado y parámetros de filtrado aplicados (proyecto, subproyecto, Itemplan o filtro por contrata).
* **`RN-FIJ-017` (Carácter Estrictamente Informativo, Blindaje Read-Only y Aislamiento Territorial por EECC):**
  * **Inmutabilidad y Cero Hipervínculos:** La grilla opera como un tablero de solo lectura para auditoría técnica y económica. Queda terminantemente prohibida la inclusión de hipervínculos de navegación sobre la columna `ITEMPLAN` y la existencia de botones de acción o modificación en las filas.
  * **Aislamiento Territorial de Datos por EECC:** Para usuarios pertenecientes a Empresas Colaboradoras (`TERRITORIO_INGENIERIA_CONTRATAS` [ID 127]), el sistema aplica un filtro obligatorio e inalterable por el código de la contrata asociada a la sesión. La grilla y los reportes exportados (Excel/CSV) contendrán única y exclusivamente las órdenes asignadas a su razón social, garantizando la confidencialidad y segregación de información entre contratistas.

### 3.2 Mensajería Oficial del Sistema (SSOT Desduplicada)

* `MSG-FIJ-741`: *"Su sesión ha caducado, recargue la página nuevamente."* (Token de autenticación expirado o inválido).
* `MSG-FIJ-742`: *"Acceso denegado: Se requiere Permiso DB 65 para consultar la bandeja de pendientes PIN."* (Intento de acceso o exportación por usuario sin el perfil autorizado).
* `MSG-FIJ-743`: *"No se encontraron órdenes de Planta Interna pendientes con los filtros aplicados."* (Búsqueda o exportación sin registros en la cartera activa).
* `MSG-FIJ-744`: *"Ocurrió un error al compilar los registros de la bandeja de pendientes."* (Falla en el servicio durante la compilación del reporte).
* `MSG-FIJ-746`: *"Consulta de órdenes de Planta Interna en ejecución completada con éxito."* (Recuperación y despliegue conforme de los datos tabulares).

---

## 4. Flujo Operativo y Proceso de Negocio (Mermaid Flowchart)

```mermaid
flowchart TD
    subgraph Actores ["1. Usuarios Autorizados (Gestor TDP / Operador EECC)"]
        A(["🟢 Inicio: Auditoría y Exportación PIN"])
        ingreso["🖥️ Acceso a Bandeja de Pendientes (/bandPendientes)"]
        eval_perm{"¿Usuario cuenta con Permiso DB ID 65 activo?"}
        aplica_filtro["🎛️ Aplicar Filtros: Proyecto, Subproyecto autocompletable o Itemplan"]
        aplica_eecc{"¿El usuario pertenece a una Empresa Colaboradora EECC?"}
        filtro_eecc["🔒 Inyectar automáticamente filtro por Contrata del usuario (RN-FIJ-017)"]
        vista_global["🌐 Desplegar cartera completa de órdenes PIN (TDP)"]
        visualiza_grilla["📋 Visualizar Grilla Read-Only (11 Columnas | Itemplan Texto Plano | Cero Botones Fila)"]
        opcion_util{"¿Qué acción utilitaria desea realizar el usuario?"}
    end

    subgraph UtilitariosUI ["2. Controles Utilitarios de Inspección"]
        modo_full["🖥️ Clic en 'btnPantallaCompleta': Grilla maximizada en monitor"]
        restaura_full["↩️ Clic nuevamente: Restaurar vista estándar"]
        modo_print["🖨️ Clic en 'btnImprimir': Vista de impresión limpia (@media print)"]
        imprime_doc["📄 Diálogo del Navegador: Guardar PDF o Imprimir Físico"]
    end

    subgraph Exportacion ["3. Servicio de Exportación y Auditoría Pasiva"]
        export_excel["📥 Clic en 'btnExportarExcel': Solicitar formato .xlsx"]
        export_csv["📥 Clic en 'btnExportarCsv': Solicitar formato .csv UTF-8"]
        spn_on["⏳ Activar spinner de progreso 'spnExportacionReporte'"]
        compila_datos["⚙️ Compilar universo filtrado completo (11 Columnas y Decimales Precisos)"]
        log_auditoria["🛡️ Asentar estampa de auditoría pasiva en logs (RN-GLO-002)"]
        descarga_archivo["💾 Descargar archivo en equipo local"]
        toast_ok["🔔 Desplegar notificación flotante 'tstNotificacionDescarga'"]
    end

    subgraph Cierre ["4. Conclusión"]
        fin_ok(["🔴 Fin: Inspección o Conciliación Concluida"])
        fin_seguridad(["⚠️ Fin con Error: Acceso Denegado por Seguridad (MSG-FIJ-742)"])
    end

    A --> ingreso
    ingreso --> eval_perm
    eval_perm -->|No| fin_seguridad
    eval_perm -->|Sí| aplica_filtro
    aplica_filtro --> aplica_eecc
    aplica_eecc -->|Sí: Rol EECC| filtro_eecc
    aplica_eecc -->|No: Rol TDP| vista_global
    filtro_eecc --> visualiza_grilla
    vista_global --> visualiza_grilla
    visualiza_grilla --> opcion_util

    opcion_util -->|Pantalla Completa| modo_full
    modo_full --> restaura_full
    restaura_full --> fin_ok

    opcion_util -->|Imprimir| modo_print
    modo_print --> imprime_doc
    imprime_doc --> fin_ok

    opcion_util -->|Exportar Excel| export_excel
    opcion_util -->|Exportar CSV| export_csv

    export_excel --> spn_on
    export_csv --> spn_on
    spn_on --> compila_datos
    compila_datos --> log_auditoria
    log_auditoria --> descarga_archivo
    descarga_archivo --> toast_ok
    toast_ok --> fin_ok

    opcion_util -->|Solo Lectura Pasiva| fin_ok
```

---

## 5. Comportamiento Reactivo y Estados de Interfaz To-Be

### 5.1 Modo Pantalla Completa (`btnPantallaCompleta`)
* Al hacer clic sobre `btnPantallaCompleta`, el componente interactúa con la API de pantalla completa (`document.documentElement.requestFullscreen()`).
* El contenedor de la grilla se redimensiona automáticamente al ancho y alto total de la pantalla, ocultando el menú lateral de navegación y la cabecera superior institucional.
* El ícono del botón conmuta dinámicamente de expandir a contraer (`fullscreen_exit`), permitiendo salir del modo pantalla completa al hacer clic nuevamente o al presionar la tecla `Escape`.

### 5.2 Modo Impresión Limpia (`btnImprimir`)
* Al dispararse el evento `onClick` sobre `btnImprimir`, se ejecuta `window.print()`.
* La hoja de estilos `@media print` interviene la visualización:
  * Oculta completamente la cabecera de filtros, los botones utilitarios, la barra de búsqueda rápida y los controles de paginación.
  * Ajusta el tamaño de fuente de la grilla de 11 columnas a tipografía compacta (`10px`), optimizando el ancho de página en orientación horizontal (`landscape`).
  * Inserta el membrete corporativo institucional con fecha y hora de emisión del reporte.

### 5.3 Exportación Masiva Multiformato (Excel y CSV)
* **Comportamiento Reactivo:**
  1. Al presionar `btnExportarExcel` o `btnExportarCsv`, se activa de inmediato el spinner `spnExportacionReporte` y se deshabilitan preventivamente los botones utilitarios para evitar peticiones concurrentes dobles.
  2. El cliente frontend envía los parámetros de filtrado activos (`idProyecto`, `idSubProyecto`, `itemplan`) y el formato deseado (`xlsx` o `csv`).
  3. El servicio procesa y retorna el archivo mediante flujo de datos (`Blob`).
  4. El navegador descarga automáticamente el archivo con nomenclatura normalizada: `reporte_ptr_pendientes_pin_YYYYMMDD_HHmmss.[xlsx|csv]`.
  5. Se desactiva el spinner, se habilitan los botones y se presenta la notificación `tstNotificacionDescarga`.

### 5.4 Blindaje Inmutable y Cero Navegación Accidental
* La columna `ITEMPLAN` se renderiza estrictamente en texto alfanumérico plano. No cuenta con enlaces de ancla web, ni directivas de navegación `routerLink`, ni punteros de ratón interactivos (`cursor: default`).
* La tabla carece de columnas de acciones (sin botones "Editar", "Ver Detalle", "Eliminar" o "Aprobar").

---

## 6. Escenarios Operativos y Casos de Uso Extremos

### 6.1 Auditoría Económica en Comité Presencial con Pantalla Completa
1. El Gestor de Integratel proyecta la consola durante un comité de control de obra.
2. Aplica el filtro por el subproyecto `OBRAS 020 CAPEX C.T.`.
3. Pulsa `btnPantallaCompleta`: la grilla se expande eliminando márgenes de navegación.
4. El equipo audita de forma visual las 11 columnas verificando que `TOTAL = COSTO MAT + COSTO MO` y revisa las fechas previstas de ejecución (`FEC. EJEC.`).
5. Tras concluir la sesión, el usuario presiona la tecla `Escape` y retorna a la navegación estándar.

### 6.2 Conciliación Financiera Fuera de Línea con Exportación a Excel
1. El analista de costos requiere conciliar los importes valorizados de Planta Interna con las órdenes de compra emitidas en SAP ERP.
2. Configura los filtros de búsqueda y visualiza 45 registros distribuidos en 3 páginas de la grilla.
3. Hace clic en `btnExportarExcel`.
4. El sistema compila los 45 registros correspondientes al universo completo filtrado (no únicamente los 15 de la página en pantalla).
5. Se descarga el archivo `reporte_ptr_pendientes_pin_20261109_173000.xlsx` con las 11 columnas operativas y los costos formateados como importes monetarios numéricos.
6. El analista abre el archivo en Excel y aplica tablas dinámicas sin sufrir pérdidas de precisión decimal ni errores de parseo de texto.

### 6.3 Procesamiento Automatizado con Exportación a CSV
1. El equipo de analítica requiere ingestar los datos de órdenes pendientes en una herramienta externa de Business Intelligence.
2. Hace clic en `btnExportarCsv`.
3. El sistema genera el archivo delimitado por comas con codificación UTF-8 con BOM, garantizando la preservación de caracteres en español (tildes, eñes) en nombres de centrales MDF y subproyectos (ej. `CUYA-YAURI`, `ARAR-AREQUIPA PRX`).

### 6.4 Aislamiento Territorial para Usuario de Empresa Colaboradora (EECC)
1. Un operador de la contrata `LARI` ingresa a la bandeja con perfil `TERRITORIO_INGENIERIA_CONTRATAS`.
2. El sistema aplica automáticamente el aislamiento territorial asociando su identificador de contratista.
3. El operador pulsa `btnExportarExcel`.
4. El archivo generado contiene única y exclusivamente las órdenes asignadas a `LARI`. Ninguna orden perteneciente a `DOMINION` u otras contratas figura en el reporte, garantizando la confidencialidad inter-contrata (`RN-FIJ-017`).

### 6.5 Intento de Invocación No Autorizada
1. Un usuario sin el Permiso DB ID 65 intenta acceder a la funcionalidad o invocar directamente la ruta de exportación.
2. El sistema intercepta la petición, bloquea la acción y emite la alerta `MSG-FIJ-742`.

---

## 7. Criterios de Aceptación (Gherkin BDD Exhaustivo)

```gherkin
@HU-FIJ-251 @smoke @happy_path
Escenario: Exportación exitosa de órdenes de auditoría a formato Excel
  Dado que el auditor visualiza 45 registros filtrados en la Bandeja PTR Interna Pendiente
  Cuando presiona el botón "btnExportarExcel"
  Entonces el sistema compila los 45 registros correspondientes al universo filtrado
  Y genera y descarga un archivo ".xlsx" conteniendo las 11 columnas operativas de la grilla
  Y preserva la exactitud de los importes decimales de COSTO MAT, COSTO MO y TOTAL con formato de moneda
  Y registra la estampa de auditoría pasiva en los logs de seguridad.

@HU-FIJ-251 @happy_path @csv_export
Escenario: Exportación a archivo delimitado por comas (CSV)
  Dado que el usuario requiere procesar los datos en una herramienta analítica externa
  Cuando pulsa "btnExportarCsv"
  Entonces el sistema descarga el archivo ".csv" con codificación UTF-8 con BOM sin pérdida de caracteres especiales ni tildes
  Y las 11 columnas coinciden exactamente con la disposición de la grilla en pantalla.

@HU-FIJ-251 @alternative @fullscreen
Escenario: Alternancia a modo pantalla completa
  Dado que el usuario se encuentra en la vista estándar de la bandeja
  Cuando hace clic en "btnPantallaCompleta"
  Entonces el contenedor de la grilla se expande a la resolución completa del monitor ocultando barras de navegación
  Y el ícono del botón conmuta a modo contraer
  Y al hacer clic nuevamente retorna a la vista estándar.

@HU-FIJ-251 @alternative @print
Escenario: Generación de vista de impresión tabular limpia
  Dado que el usuario requiere imprimir el reporte de órdenes en ejecución
  Cuando hace clic en "btnImprimir"
  Entonces el sistema abre el diálogo de impresión del navegador aplicando la hoja de estilo de impresión
  Y oculta los controles utilitarios de cabecera, filtros superiores y barras de navegación.

@HU-FIJ-251 @security @eecc_isolation
Escenario: Aislamiento territorial de datos para usuario de Empresa Colaboradora
  Dado que un usuario con perfil "TERRITORIO_INGENIERIA_CONTRATAS" perteneciente a la contrata "LARI" solicita exportar el reporte
  Cuando el microservicio ejecuta la consulta de exportación
  Entonces inyecta automáticamente el filtro de empresa colaboradora asociada al claim del token JWT
  Y el archivo descargado contiene únicamente las órdenes asignadas a "LARI" sin exponer información de otras contratas.

@HU-FIJ-251 @negative @security
Escenario: Denegación de acceso y exportación por falta de permisos
  Dado que un usuario sin el Permiso DB ID 65 intenta acceder a la exportación de pendientes
  Cuando invoca el servicio
  Entonces el sistema responde con error de autorización
  Y despliega la notificación de seguridad "MSG-FIJ-742".
```

---

## 8. Evidencias Visuales y Referencias As-Is

| Archivo de Evidencia | Carácter de la Evidencia | Descripción del Contenido y Desacoplamiento |
| :--- | :---: | :--- |
| [`assets/Bandeja PTR Interna Pendiente.png`](assets/Bandeja%20PTR%20Interna%20Pendiente.png) | **Homologación Oficial de Producción** | Evidencia visual de la consola operativa de Bandeja PTR Interna Pendiente de Planta Interna. Demuestra la disposición de los filtros superiores de búsqueda, la cabecera de la grilla con 11 columnas de solo lectura (`ITEMPLAN`, `PTR`, `SUBPROYECTO`, `MDF/NODO`, `ZONAL`, `EECC`, `FEC. EJEC.`, `COSTO MAT`, `COSTO MO`, `TOTAL`, `ESTADO`), el formato de texto plano inmutable del Itemplan, la paginación configurada en 15 registros por vista y la barra de herramientas con botones utilitarios de pantalla completa, impresión y exportación. |

---

## 9. Dependencias y Trazabilidad Cross-Domain

* **Flujos Antecesores y Módulos Vinculados:**
  * [bandeja_ptr_interna_pendiente_pin.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/bandeja_ptr_interna_pendiente_pin.md): Flujo maestro oficial de Bandeja de PTR Interna Pendiente PIN (`FL-FIJ-RT-BANDPENDIENTES`).
  * `HU-FIJ-249`: Consulta y filtrado multicriterio de PTRs en ejecución de Planta Interna (prerrequisito funcional directo).
  * `HU-FIJ-250`: Auditoría económica y control de fechas previstas en PTRs de Planta Interna.
  * [planta_interna.md](file:///c:/GESOSIS/migracion-aws-specs/02_contexto/flujos/fija/despliegue_fija/planta_interna/planta_interna.md): Flujo macro de ejecución y control de obras en salas técnicas.
* **Dependencias de Dominio Compartido:**
  * `usuarios`: Catálogo maestro de roles RBAC y scopes JWT OAuth2 ([usuarios.md](file:///c:/GESOSIS/migracion-aws-specs/01_glosario/dominios/usuarios.md)), evaluando los perfiles `DESPLIEGUE_REDES_GESTOR` [110], `DESPLIEGUE_REDES_JEFE` [119], `TERRITORIO_INGENIERIA_CONTRATAS` [127], `DESPLIEGUE_SOPORTE` [106] y `TI_SOPORTE` [149].

---

## 10. Matriz de Trazabilidad y Quality Gates Funcionales

* **DoR Funcional:**
  * Requerimiento formalizado a partir del input homologado y el flujo oficial `FL-FIJ-RT-BANDPENDIENTES`.
  * Matriz de controles UI estructurada con nomenclatura Java/.NET (`btnPantallaCompleta`, `btnImprimir`, `btnExportarExcel`, `btnExportarCsv`, `spnExportacionReporte`, `tstNotificacionDescarga`).
  * Reglas de negocio `RN-GLO-001`, `RN-GLO-002` y `RN-FIJ-017` catalogadas y alineadas con el glosario central.
  * Aislamiento territorial por EECC documentado exhaustivamente.
  * Cero entidades SQL/JPA en la especificación funcional (frontera respetada al 100%).
* **DoD Funcional:**
  * 6 escenarios BDD Gherkin especificados cubriendo happy path, exportación CSV, pantalla completa, impresión, aislamiento EECC y seguridad RBAC.
  * Diagrama Mermaid flowchart nativo con sintaxis Poka-Yoke (`id(["🟢 Inicio..."])`, labels con comillas dobles, cero sintaxis inválida de doble paréntesis).
  * Cero tags HTML (cero etiquetas de marcado web como br, div, span, table, etc.).
  * Cero caracteres tabulador (`\t`).
  * Evidencia visual de producción formalmente referenciada en `assets/Bandeja PTR Interna Pendiente.png`.
  * Suite documental generada con estado `Generated`.
