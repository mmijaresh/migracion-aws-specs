---
flow_id: "FL-FIJ-SUB-040-05-AUDITORIA-HISTORIAL-MODAL"
name: "Sub-Flujo de Auditoría y Bitácora Histórica de Cotización en Modal"
domain: "fija"
subdomain: "despliegue_fija"
application: "Plan Obra 2.0 / HubLean"
version: "1.0.0"
status: "IN_REVIEW"
permission_db_id: 114
permission_parent_id: 230
module_id: 2
route: "/Cotizacion/historico"
legacy_controller: "cf_cotizacion/C_registrar_cotizacion"
legacy_view: "vf_cotizacion/v_registrar_cotizacion"
legacy_model: "mf_cotizacion/m_log_cotizacion"
parent_epic: "HL-133"
parent_flow: "02_contexto/flujos/fija/despliegue_fija/cotizacion/cotizacion-registro_cotizacion_red.md"
child_stories:
  - "HU-FIJ-040-05"
participants:
  - "GESTOR DE OBRA / INTEGRATEL TDP Perfil Gestor de Cotizaciones / TDP [92]"
  - "EMPRESA COLABORADORA (EECC / CONTRATA)"
  - "SISTEMA ORQUESTADOR / HUBLEAN CORE"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-COT-05"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
jira_metadata:
  parent_epic: "HL-133"
  epic_key: "HL-133"
  epic_name: "Despliegue Fija - Cotizacion"
  priority: "Major"
  labels: ["fija", "cotizacion"]
  child_stories:
    - "HU-FIJ-040-05"
legacy_trace:
  route: "/Cotizacion/historico"
  controller: "C_registrar_cotizacion"
  method: "index"
  permission_db_id: 114
  tables_read: ["planobra", "cotizacion_sisego"]
  views: ["v_registrar_cotizacion"]
---

# Sub-Flujo de Auditoría y Bitácora Histórica de Cotización en Modal (`/Cotizacion/historico`)

> **Identificador del Flujo:** `FL-FIJ-SUB-040-05-AUDITORIA-HISTORIAL-MODAL`  
> **Dominio de Negocio:** `fija` (Red Fija) | **Subdominio:** `despliegue_fija`  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador Backend:** `controllers/cf_cotizacion/C_registrar_cotizacion.php`  
> **Permiso DB:** `114` (`Registro de Cotizacion RED`, Padre: `230` - `Cotización`, Módulo: `2` - Red Fija) | **Ruta:** `/Cotizacion/historico`  
> **Épica Madre:** `HL-133` | **Flujo Padre:** [`cotizacion-registro_cotizacion_red.md`](../cotizacion-registro_cotizacion_red.md)  
> **Historias Hijas:** `HU-FIJ-040-05`  
> **Reglas Asociadas:** `RN-GLO-001`, `RN-GLO-002`, `RN-FIJ-001`, `RN-COT-05`  
> **Estado:** `IN_REVIEW (En Proceso de Homologación y Validación SSOT)`  

---

## 1. Objetivo, Alcance y Gobernanza RACI

### 1.1 Propósito Operacional
Proveer la inspección forense y consulta cronológica inmutable de toda la vida transaccional del expediente de cotización de una obra de Red Fija. Este subproceso se activa bajo demanda al accionar el icono de reloj (`zmdi-time`) en la columna `HISTORIAL` de la consola de registro (`/reCoti`). El sistema recupera el registro cronológico desde la bitácora `log_cotizacion`, resolviendo la identidad del operador responsable mediante cruce relacional con la tabla `usuario` y tipificando el evento contra el catálogo normativo `log_cotizacion_acciones`. La información se presenta estructurada en una ventana modal flotante (`#modalLogCotizacion`) sin recargar la pantalla ni perder la vista de trabajo del operador.

### 1.2 Matriz RACI
| Actividad Operativa / Fase | Gestor de Obra TDP Perfil Gestor de Cotizaciones / TDP [92] | Empresa Colaboradora (EECC) | Sistema Orquestador / HubLean Core |
|---|:---:|:---:|:---:|
| **1. Disparo de Consulta de Bitácora** | **A / R** | **A / R** | **S** (Valida código unívoco de obra Itemplan) |
| **2. Resolución Forense de Eventos y Catálogo** | I | I | **S** (Extrae historial cronológico cruzando usuario y tipificación) |
| **3. Formateo y Renderizado en Modal** | I | I | **S** (Compila grilla de 4 columnas y despliega `#modalLogCotizacion`) |
| **4. Cierre y Retorno a Consola Operativa** | **A / R** | **A / R** | **S** (Restaura interacción en grilla principal sin recarga) |

---

## 2. Precondiciones y Catálogos de Dominio

### 2.1 Requisitos de Entrada
1. **Autenticación y Autorización RBAC:** Sesión activa con el Permiso DB `114` (**`Registro de Cotizacion RED`**, Menú Padre `230` - `Cotización`, Módulo `2` - Red Fija), asignado normativamente a los perfiles **`GESTOR DE OBRA` (Perfil Gestor de Cotizaciones / TDP [92])**, **`EECC DISENO` / `GESTOR EECC PEXT` (Perfiles 19, 86 - Contratas)**, **`ADMINISTRADOR` (Perfil Administrador TDP [4])** y **`TERRITORIO_INGENIERIA_GESTOR` (Perfil Auditor Financiero [145])** según la matriz oficial del Catálogo Maestro Fija.
2. **Identificador Unívoco de Obra:** Código de Itemplan válido y no nulo capturado desde la fila de la cotización seleccionada.
3. **Catálogo Oficial de Acciones Tipificadas de Bitácora (`log_cotizacion_acciones` / `RN-COT-05`):**
   - **Acción `1` (`ENVIO DE COTIZACION`):** Remisión vinculante de la cotización hacia la bandeja de validación gerencial de Telefónica.
   - **Acción `2` (`ENVIO A EECC`):** Transferencia formal de custodia operativa a la Empresa Colaboradora (`responsable = 2`).
   - **Acción `3` (`ACTUALIZACION DE CENTRAL`):** Asignación o modificación territorial de Central, Zonal y Empresa Colaboradora.
   - **Acción `4` (`ACTUALIZACION DE MONTO`):** Registro, actualización o recálculo de importes de Mano de Obra (MO), Materiales (MAT) y duración de obra.
   - **Acción `5` (`REGISTRO DE EVIDENCIA`):** Carga inicial o reemplazo del archivo técnico de sustento en formato PDF.
   - **Acción `6` (`RECHAZO DE COTIZACION`):** Desestimación gerencial definitiva de la propuesta económica durante la validación.
   - **Acción `7` (`DEVOLUCION DE COTIZACION`):** Retorno de la cotización a la contrata para subsanación de observaciones técnicas.
   - **Acción `8` (`APROBACION DE COTIZACION`):** Conformidad técnico-presupuestal emitida por el Validador TDP para pase a ejecución de obra.

---

## 3. Paso a Paso Funcional y Transaccional

### 3.1 Disparo y Solicitud de Trazabilidad
1. En la consola de registro de cotizaciones (`/reCoti`), el operador (Gestor TDP o Contrata EECC) localiza el expediente de su interés y acciona el botón con icono de reloj en la columna `HISTORIAL`.
2. La interfaz de usuario captura el identificador del expediente (`itemplan`) y solicita la consulta de la bitácora al servicio `/Cotizacion/historico`.

### 3.2 Extracción Relacional y Resolución Forense en Backend
1. El backend recibe la solicitud y evalúa la presencia del parámetro `itemplan`:
   - Si el identificador es nulo o vacío, interrumpe el procesamiento y retorna la excepción funcional: `"Debe ingresar itemplan."`.
2. Con el identificador validado, el sistema consulta el repositorio de auditoría ejecutando la correlación de datos de negocio:
   - **Tabla Base de Auditoría:** `log_cotizacion` filtrada estrictamente por el código de obra (`itemplan`).
   - **Resolución de Identidad de Usuario:** Cruce relacional con la tabla `usuario` para obtener el nombre completo y apellidos del operador actuante (`Concat(u.nombres, ' ', u.ape_paterno, ' ', u.ape_materno)`).
   - **Tipificación de la Operación:** Cruce con `log_cotizacion_acciones` para traducir el identificador numérico de acción en su descripción canónica de negocio (`accion_desc`), con contingencia ante acciones no catalogadas.
   - **Formateo Temporal:** Conversión de la marca temporal del sistema al formato estándar de presentación: `DD/MM/YYYY HH:MM:SS`.
   - **Ordenamiento Cronológico Forense:** Ordenamiento descendente estricto por fecha y consecutivo de registro (`fecha_creacion DESC, id DESC`), situando en primer lugar el evento más reciente.
3. El sistema compila la estructura visual en formato de tabla compuesta por 4 columnas normativas:
   - **Fecha:** Timestamp exacto de ocurrencia del evento.
   - **Usuario:** Nombre y apellidos del colaborador que ejecutó la acción.
   - **Acción:** Descripción tipificada de la operación de negocio.
   - **Comentario:** Detalle circunstanciado, valores previos/actualizados o justificación de devolución/rechazo registrada por el usuario.
4. Si la obra no registra transacciones previas en bitácora, el sistema genera una fila informativa única con el texto literal: `"Sin registros"`.
5. El backend retorna el paquete de respuesta con estado exitoso (`error = 0`) y la tabla compilada (`tablaLog`).

### 3.3 Despliegue en Ventana Modal y Cierre
1. El frontend recibe la confirmación exitosa e inyecta la estructura HTML recibida en el contenedor `#contTablaLogCotizacion`.
2. Despliega la ventana modal `#modalLogCotizacion`.
3. El operador revisa la secuencia de custodia, fechas de envío y comentarios históricos.
4. Al concluir la fiscalización, el operador pulsa el botón de cierre del modal, retornando inmediatamente a la grilla de cotizaciones sin alteración de sus filtros de búsqueda ni recarga de página.

---

## 4. Diagramas del Proceso (Mermaid Nativo)

### 4.1 Diagrama de Navegación y Decisión Operativa
```mermaid
flowchart TD
    Inicio([🟢 Inicio: Consulta de Historial]) --> ClicHistorial["Operador Pulsa Icono de Reloj en Columna HISTORIAL"]
    
    ClicHistorial --> ValidarItemplan{"¿Identificador de Obra Válido y Presente?"}
    
    ValidarItemplan -- "No" --> AlertaFalta["Interrumpir Operación y Exigir Código de Itemplan"]
    AlertaFalta --> FinInvalido([🔴 Fin: Consulta Cancelada])
    
    ValidarItemplan -- "Sí" --> SolicitarBitacora["Solicitar Historial Cronológico de Cotización"]
    
    SolicitarBitacora --> ConsultarRepositorio["Consultar Bitácora Histórica por Código de Obra"]
    ConsultarRepositorio --> ResolverIdentidad["Cruzar Datos de Operador y Resolver Nombre Completo"]
    ResolverIdentidad --> HomologarAccion["Tipificar Operación según Catálogo Normativo de Acciones"]
    
    HomologarAccion --> EvaluarEventos{"¿Existen Eventos Registrados para la Obra?"}
    
    EvaluarEventos -- "Sí" --> CompilarTabla["Estructurar Grilla Cronológica con Fecha, Usuario, Acción y Comentarios"]
    EvaluarEventos -- "No" --> GenerarFilaVacia["Generar Fila Informativa: Sin registros"]
    
    CompilarTabla --> InyectarContenedor["Inyectar Grilla Compilada en Contenedor del Modal"]
    GenerarFilaVacia --> InyectarContenedor
    
    InyectarContenedor --> MostrarModal["Desplegar Ventana Modal de Bitácora Histórica"]
    MostrarModal --> CierreOperador["Operador Revisa Línea de Tiempo y Cierra Ventana Modal"]
    CierreOperador --> FinExito([🔴 Fin: Auditoría Forense Concluida])
```

### 4.2 Diagrama de Secuencia E2E
```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador Autorizado (Gestor TDP / Contrata EECC)
    participant UI as Consola Web (/reCoti)
    participant Modal as Ventana Modal (#modalLogCotizacion)
    participant Backend as Controlador de Cotizaciones
    participant Repositorio as Repositorio de Bitácora y Usuarios

    Operador->>UI: Clic en icono de reloj en fila de cotización
    UI->>Backend: Solicita bitácora histórica suministrando código de Itemplan
    Backend->>Backend: Valida presencia y formato de código de obra
    Backend->>Repositorio: Consulta eventos de bitácora ordenados descendentemente
    Repositorio->>Repositorio: Cruza log con datos de usuario y catálogo de acciones
    Repositorio-->>Backend: Retorna lista de eventos forenses tipificados
    Backend->>Backend: Compila grilla HTML de 4 columnas (Fecha, Usuario, Acción, Comentario)
    Backend-->>UI: Retorna confirmación exitosa y grilla compilada
    UI->>Modal: Inyecta grilla HTML en contenedor interno
    UI->>Modal: Despliega ventana modal en primer plano
    Operador->>Modal: Examina cadena de custodia, transiciones y justificaciones
    Operador->>Modal: Clic en botón cerrar
    Modal-->>UI: Oculta modal y restituye foco en grilla de cotizaciones
```

---

## 5. Puntos de Integración y Servicios

| Componente | Tipo de Interfaz | Recurso / Destino | Descripción de la Operación |
|---|---|---|---|
| **Consola Web** | Petición Asíncrona POST | `/Cotizacion/historico` | Transmisión del código de Itemplan y recepción de grilla de auditoría |
| **Controlador Orquestador** | PHP CodeIgniter | `C_registrar_cotizacion -> getLogCotizacionItemplan` | Validación de parámetros de entrada y compilación de grilla HTML |
| **Modelo de Bitácora** | Consulta Relacional | `m_log_cotizacion -> getLogByItemplan` | Extracción de eventos cruzando `log_cotizacion`, `usuario` y `log_cotizacion_acciones` |
| **Interfaz de Usuario** | Diálogo Modal Bootstrap | `#modalLogCotizacion` | Despliegue en ventana flotante de la bitácora cronológica |

---

## 6. Matriz de Excepciones y Mensajes de Negocio Literal en Pantalla

| Causa / Disparador del Error | Código Formal SSOT | Condición de Control / Excepción | Área Responsable (Catálogo SSOT) | Comportamiento del Sistema | Mensaje de Negocio Literal en Pantalla |
|---|---|---|---|---|---|
| **Caducidad o Pérdida de Sesión** | `MSG-FIJ-001` | Sesión inactiva al solicitar el historial | Mesa de Ayuda / Soporte de Acceso | Redirecciona a la pantalla de autenticación del sistema | `"Su sesión ha caducado. Por favor, ingrese sus credenciales nuevamente."` |
| **Permisos Insuficientes** | `MSG-FIJ-002` | Usuario sin rol autorizado ni Permiso DB 114 | Seguridad y Accesos TI | Inhabilita controles y restringe la visualización | `"Acceso denegado. No dispone de los privilegios requeridos para esta operación."` |
| **Omisión de Parámetro de Obra** | `MSG-FIJ-075` | Invocación sin código de Itemplan o parámetro nulo | Validación Funcional | Interrumpe la operación y rechaza la petición | `"Debe ingresar itemplan."` |
| **Fallo en Extracción de Bitácora** | `MSG-FIJ-076` | Error de red o base de datos al consultar el historial | Soporte de Datos e Integración | Muestra notificación de advertencia | `"Aviso: No se pudo obtener el historial"` |
| **Bitácora Sin Registros Previos** | `MSG-FIJ-077` | Obra recién ingresada sin eventos de modificación | Operaciones y Supervisión | Puebla la grilla con fila indicativa neutral | `"Sin registros"` |

---

## 7. Reglas de Negocio Vinculadas

- **`RN-GLO-001` (Control de Acceso RBAC por Módulo):** El acceso al log de auditoría exige permisos vigentes en el módulo paquetizado.
- **`RN-GLO-002` (Auditoría Integral de Operaciones):** Todo cambio operativo asienta inmutablemente usuario, fecha y glosa en la bitácora de cotizaciones.
- **`RN-FIJ-001` (Invariante de Estados de Itemplan):** Las transiciones mostradas reflejan la máquina de estados formal de Red Fija.
- **`RN-COT-05` (Despacho Mandatorio a Validación):** Registra eventos tipificados para control contractual de plazos y responsabilidades entre Telefónica y contratas.

---

## 8. Criterios de Aceptación y Modelo INVEST

### 8.1 Catálogo de Capacidades Operativas del Módulo

#### Capacidad 5: Auditoría Forense y Trazabilidad en Diálogo Modal [HU-FIJ-040-05]
* **Propósito Operativo:** Brindar visibilidad completa y ordenada de todas las operaciones, transiciones de custodia, actualizaciones económicas y justificaciones técnicas efectuadas sobre la obra.
* **Criterios de Entrada:** Selección de una cotización mediante el botón de historial en la grilla `/reCoti`.
* **Lógica de Decisión y Reglas de Negocio:**
  - **Eje 1: Validación de Identificador:** Exige parámetro Itemplan válido y no nulo.
  - **Eje 2: Extracción Cronológica:** Consulta eventos en la bitácora ordenados de forma descendente por fecha.
  - **Eje 3: Resolución de Nombres y Acciones:** Cruza con la tabla de usuarios para nombre completo y con el catálogo de acciones tipificadas.
  - **Eje 4: Despliegue Modal:** Puebla `#contTablaLogCotizacion` y abre `#modalLogCotizacion`.
* **Resultado y Efecto de Negocio:** Supervisión transparente y resolución ágil de discrepancias operativas entre Telefónica y empresas colaboradoras.
* 📌 **Traza Legacy de Verificación:** Controlador `C_registrar_cotizacion.php` (`getLogCotizacionItemplan()`), modelo `m_log_cotizacion.php` (`getLogByItemplan()`) y vista `v_registrar_cotizacion.php` (`openLogCotizacion()`).

### 8.2 Impacto en Procesos Consumidores (Downstream Referencial)
1. **Fiscalización de Tiempos y SLA Contractuales:** Permite determinar con precisión forense las demoras imputables a Telefónica o a la Contrata a lo largo del proceso de cotización.

### 8.3 Criterios de Aceptación para Historias de Usuario (INVEST)

#### Escenario 1: Despliegue Exitoso de Historial con Eventos Registrados
* **Dado que** el operador autenticado con Permiso DB `114` visualiza la grilla `/reCoti`,
* **Cuando** hace clic en el icono de reloj en la columna `HISTORIAL` de una obra con actividad previa,
* **Entonces** el sistema consulta la bitácora histórica, resuelve los nombres de usuario y acciones normativas, compila la grilla de 4 columnas (Fecha, Usuario, Acción, Comentario) y abre el diálogo modal `#modalLogCotizacion`.

#### Escenario 2: Despliegue en Obra Sin Eventos Históricos
* **Dado que** una obra recién creada no registra transacciones previas en bitácora,
* **Cuando** el operador solicita su historial,
* **Entonces** el sistema despliega el diálogo modal con una fila informativa única que indica `"Sin registros"`.

#### Escenario 3: Notificación ante Fallo de Red o Comunicación
* **Dado que** ocurre un corte de comunicación al consultar el historial,
* **Cuando** la petición de consulta es rechazada por el servidor,
* **Entonces** el sistema emite la advertencia preventiva `"Aviso: No se pudo obtener el historial"`.
