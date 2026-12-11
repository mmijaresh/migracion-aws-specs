---
flow_id: "FL-FIJ-RT-BANDEJARECHAZADOS"
name: "Flujo Oficial de Bandeja de PTR Rechazadas de Planta Interna (PIN)"
domain: "fija"
subdomain: "despliegue_fija"
bounded_context: "planta_interna"
application: "HubLean / Plan Obra 2.0"
version: "2.3.0"
status: "OBSERVADO_CRITICO"
parent_flow: "planta_interna.md"
jira_metadata:
  parent_epic: "HL-133"
  child_stories:
    - "HU-FIJ-246"
    - "HU-FIJ-247"
    - "HU-FIJ-248"
  antecessor_stories: []
  successor_stories: []
legacy_trace:
  route: "/bandejaRechazados"
  permission_db_id: 103
  permission_name: "Bandeja PO Rechazadas"
  controller: "controllers/cf_plantaInterna/C_bandeja_rechazadas.php"
rbac:
  authorized_profiles:
    - id: 110
      name: "DESPLIEGUE_REDES_GESTOR"
      role: "Gestor de Redes (TDP)"
    - id: 119
      name: "DESPLIEGUE_REDES_JEFE"
      role: "Jefatura de Despliegue (TDP)"
    - id: 106
      name: "DESPLIEGUE_SOPORTE"
      role: "Soporte de Despliegue (TDP)"
  legacy_restricted_profiles:
    - id: 127
      name: "TERRITORIO_INGENIERIA_CONTRATAS"
      role: "EECC (Asignado en BD Legacy pero sin operación en la práctica)"
target_architecture:
  frontend: "Angular 18+ (LTS)"
  backend: "Genesis / Spring Boot 3 (Java 21+)"
applicable_business_rules:
  - "RN-GLO-001"
  - "RN-GLO-002"
  - "RN-FIJ-001"
  - "RN-FIJ-002"
  - "RN-FIJ-011"
  - "RN-FIJ-015"
  - "RN-FIJ-016"
  - "RN-FIJ-017"
  - "RN-FIJ-018"
  - "RN-FIJ-019"
  - "RN-FIJ-020"
---

# Flujo Oficial de Bandeja de PTR Rechazadas de Planta Interna (PIN) (`/bandejaRechazados`)

> **Identificador del Flujo:** `FL-FIJ-RT-BANDEJARECHAZADOS`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Subdominio / Bounded Context:** `planta_interna` (`despliegue_fija`)  
> **Sistema Orquestador:** `HubLean` / `Plan Obra 2.0`  
> **Flujo Macro Maestro:** [planta_interna.md](planta_interna.md) (Ciclo de Vida General de Planta Interna)  
> **Flujos Relacionados:** [bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md), [bandeja_aprobacion_interna_pin.md](bandeja_aprobacion_interna_pin.md), [bandeja_validacion_pin.md](bandeja_validacion_pin.md)  
> **Controlador Backend Legacy:** `controllers/cf_plantaInterna/C_bandeja_rechazadas.php` (`/bandejaRechazados`, Permiso ID: 103)  
> **Permiso Oficial RBAC:** `ID 103` — **Bandeja PO Rechazadas** ([fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md))  
> **Épica Madre:** `HL-133` | **Historias Hijas:** `HU-FIJ-246`, `HU-FIJ-247`, `HU-FIJ-248`  
> **Reglas de Negocio Vinculadas:** [RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md), [RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md), [RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-002](../../../../../01_glosario/reglas_negocio/fija.md), [RN-FIJ-011](../../../../../01_glosario/reglas_negocio/fija.md)  
> **Estado de Homologación:** `OBSERVADO_CRITICO` (Especificación funcional con Dictamen Arquitectural de Vacío Funcional)  

---

## 1. Identificación, Caracterización y Condición de Ingreso

### 1.1 Actores y Responsabilidad Exclusiva
* **Rol Responsable:** **Gestor de Integratel (TDP)**.
* **Naturaleza del Módulo:** Opera como una herramienta de **mantenimiento técnico y económico excepcional y correctivo** para modificar partidas, actividades y metrados de Órdenes de Trabajo (PTR / PO) que fueron previamente desestimadas o rechazadas.
* **Aislamiento Operativo:** La Empresa Colaboradora (**EECC**) **NO opera esta bandeja**. El acceso y la facultad de reconfiguración económica recaen exclusivamente en el personal interno de TDP.

### 1.2 Objetivo del Módulo
Permitir la edición directa, adición o retiro de partidas y actividades sobre una PTR o PO que fue rechazada en Planta Interna, recalculando y ajustando los montos económicos de **Mano de Obra (MO)** y **Materiales (MAT)** fuera de las compuertas estándar de cotización o liquidación.

### 1.3 Condición de Entrada (Comportamiento AS IS)
En la implementación actual del sistema legacy, la bandeja lista órdenes asociadas a códigos de Itemplan de Planta Interna que se encuentran en **CUALQUIER estado operativo del ciclo de vida**:
$$\text{Pre-Diseño} \quad / \quad \text{Diseño} \quad / \quad \text{En Obra} \quad / \quad \text{Pre Liquidado} \quad / \quad \text{Terminado} \quad / \quad \text{En Certificación} \quad / \quad \text{Certificado}$$

*(Ver Sección 5 para el análisis crítico del vacío funcional derivado de esta condición de ingreso indiscriminada).*

### 1.4 Matriz de Gobernanza RBAC y Perfiles Autorizados (SSOT)

Conforme al catálogo maestro [fija_catalogo_permisos_y_perfiles.md](../../../../../01_glosario/insumos/fija/fija_catalogo_permisos_y_perfiles.md), el permiso oficial asociado es el **Permiso DB ID `103` (`Bandeja PO Rechazadas`)**, categorizado en *Mantenimiento y Configuración*:

| ID Perfil | Nombre Oficial del Perfil Técnico | Área Funcional | Scope JWT Requerido | Rol Operativo en el Módulo |
| :---: | :--- | :--- | :---: | :--- |
| `110` | **`DESPLIEGUE_REDES_GESTOR`** | Despliegue Red Fija | `fija:redes:gestor` | **Gestor de Redes TDP:** Mantenimiento y reconfiguración excepcional de partidas en PTRs rechazadas. |
| `119` | **`DESPLIEGUE_REDES_JEFE`** | Despliegue Red Fija | `fija:jefe:aprobador` | **Jefatura de Despliegue TDP:** Supervisión ejecutiva de solicitudes de exceso y modificaciones de alcance. |
| `106` | **`DESPLIEGUE_SOPORTE`** | Despliegue Red Fija | `fija:admin:soporte` | **Soporte de Despliegue TDP:** Asistencia técnica y auditoría en la edición de órdenes. |
| `127` | **`TERRITORIO_INGENIERIA_CONTRATAS`** | Empresa Colaboradora | `fija:eecc:operador` | *Asignado en BD Legacy pero sin operación en la práctica (inconsistencia SoD a subsanar en To-Be).* |

---

## 2. Filtros Superiores de Búsqueda y Controles Utilitarios

La cabecera superior del módulo dispone de los siguientes criterios combinables de filtrado:

### 2.1 Catálogo de Filtros Superiores de Búsqueda (Matriz 2x3)

La cabecera superior dispone de 6 selectores de filtrado organizados visualmente en una cuadrícula de 2 filas por 3 columnas, conforme a la evidencia de producción (`assets/Bandeja PTR Rechazadas.png`):

| N° | Filtro / Control | Tipo de Control UI | Valores y Origen de Datos | Función Operativa y Comportamiento |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **SUB PROYECTO** | Menú desplegable (`select`) | Maestro de subproyectos activos de PIN (ej. `ADECUACIONES INDOOR/OUTDOOR`, `VIDEO DIGITAL`, etc.) | Delimita las órdenes rechazadas según la tipología técnica o línea de inversión. |
| **2** | **EECC** | Menú desplegable (`select`) | Catálogo de Empresas Colaboradoras (ej. `LARI`, `COBRA`, `DOMINION`, etc.) | Filtra las órdenes por la contratista que tuvo asignada la ejecución física. |
| **3** | **ZONAL** | Menú desplegable (`select`) | Demarcaciones zonales operativas (ej. `ICA`, `LIMA OESTE`, `LIMA ESTE`, etc.) | Filtra las órdenes según el ámbito geográfico de la central técnica o nodo. |
| **4** | **MES PREVISTO EJECUCION** | Menú desplegable (`select`) | 12 meses cronológicos (Enero a Diciembre) | Filtra por el periodo mensual planificado originalmente para la ejecución. |
| **5** | **AREA** | Menú desplegable (`select`) | `MO_PIN` (Mano de Obra PIN), `MAT_PIN` (Materiales PIN) | Permite discriminar las órdenes según la naturaleza del presupuesto técnico. |
| **6** | **USUARIO** | Menú desplegable (`select`) | Catálogo de usuarios y gestores del sistema | Filtra los expedientes por la cuenta del gestor o usuario asignado a la orden. |

### 2.2 Controles Utilitarios de la Grilla

* **Buscador Rápido ("Buscar registros..."):** Campo de texto reactivo en la cabecera que realiza filtrado dinámico en tiempo real sobre la grilla (por Itemplan, Subproyecto, PTR o EECC).
* **Paginación Configurable ("15 Registros"):** Selector de paginación establecido por defecto en **15 registros por vista**, con opciones configurables para ampliar a **30**, **45** o **Todo**.
* **Botones Utilitarios de Cabecera:**
  * **Pantalla Completa (Full Screen):** Maximiza el área visual de la tabla.
  * **Botón Imprimir:** Genera vista de impresión limpia del reporte tabular.
  * **Botones de Descarga:** Exportación del set de datos en formatos **CSV** y **Excel (.xlsx)**.

---

## 3. Estructura de la Tabla Principal (12 Columnas)

La grilla consolida la relación de PTRs rechazadas para su auditoría y mantenimiento. De acuerdo con las evidencias reales de producción (`assets/Bandeja PTR Rechazadas.png`), cuenta estrictamente con **12 columnas operativas**:

| N° | Cabecera Oficial | Tipo de Dato | Formato Visual | Función Operativa y Semántica de Negocio |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **ACCIÓN** | Componente UI | Ícono interactivo | Despliega los disparadores operativos: (1) Ícono de valorización `[$]`, y (2) Botón de edición con ícono de lápiz ("Editar PTR"). En el diseño To-Be se elimina cualquier campo de texto en blanco residual. |
| **2** | **PTR** | Alfanumérico | Texto estándar (ej. `2019-25060013`) | Código unívoco identificador de la PTR / PO en estado rechazado. |
| **3** | **ITEM PLAN** | Alfanumérico (10 car.) | Texto plano (ej. `19-2520600013`) | Código identificador del Itemplan o plan de obra vinculado a la orden. |
| **4** | **SUB PROY** | Texto | Texto descriptivo (ej. `ADECUACIONES INDOOR/OUTDOOR`) | Subproyecto técnico al que pertenece la obra (cabecera abreviada en pantalla). |
| **5** | **ZONAL** | Texto | Texto geográfico (ej. `ICA`, `LIMA OESTE`) | Demarcación territorial de la central o nodo técnico. |
| **6** | **EECC** | Texto | Razón social (ej. `LARI`, `COBRA`) | Empresa colaboradora asignada para los trabajos de la orden. |
| **7** | **DES. AREA** | Alfanumérico | Etiqueta estándar (ej. `MO_PIN`) | Clasificación técnica del área presupuestal asignada a la PTR. |
| **8** | **FEC. PREVISTA** | Fecha (`YYYY-MM-DD`) | Fecha formal (ej. `2020-01-01`) | Fecha prevista de ejecución programada originalmente para la PTR. |
| **9** | **VALOR MAT** | Decimal Moneda (PEN) | Numérico con decimales (ej. `0.00`, `4,168.50`) | Importe acumulado de materiales registrado en la PTR. |
| **10** | **VALOR MO** | Decimal Moneda (PEN) | Numérico con decimales (ej. `129.57`, `453.50`) | Importe acumulado de mano de obra según partidas y baremos de la PTR. |
| **11** | **TOTAL** | Decimal Moneda (PEN) | Numérico con decimales (ej. `129.57`, `4,622.00`) | Importe consolidado de la PTR: $\text{TOTAL} = \text{VALOR MAT} + \text{VALOR MO}$. |
| **12** | **ESTADO** | Numérico / Badge | Código `01` (As-Is) / Insignia (To-Be) | Estado operativo de la PTR. *(Ver Sección 3.1 para análisis de normalización del campo)*. |

### 3.1 Normalización del Campo ESTADO: Código '01' (As-Is) vs Insignia 'RECHAZADA' (To-Be)

> [!NOTE] Diagnóstico Funcional y Directiva UI To-Be (Poka-Yoke)
> * **Comportamiento As-Is en Producción:**  
>   Tal como se evidencia en la captura real (`assets/Bandeja PTR Rechazadas.png`), la columna 12 (**ESTADO**) muestra en todas las filas el valor alfanumérico crudo **`01`**. En el modelo relacional legacy (`ptr_planta_interna`), el valor `01` representa el código de estado interno para las órdenes que han sido rechazadas o devueltas por el gestor técnico.
> * **Dictamen de Modernización To-Be (Angular 18+):**  
>   Mostrar un código numérico crudo (`01`) viola las directivas de experiencia de usuario. En el sistema To-Be, el frontend sustituye el valor `01` por un componente visual de insignia (`bdgEstadoPtr` / `mat-chip`) con estilo de rechazo (fondo rojo/ámbar) y texto legible **`RECHAZADA`** *(subestado exclusivo de la entidad **PTR / PO** en `ptr_planta_interna`, distinto del estado del Itemplan en `planobra`)*, preservando en el DTO de backend el código `01` para interoperabilidad con los servicios de base de datos.
>
> **Ejemplos de Registros Reales de Producción (`assets/Bandeja PTR Rechazadas.png`):**
> * `2019-25060013 | 19-2520600013 | ADECUACIONES INDOOR/OUTDOOR | ICA | LARI | MO_PIN | 2020-01-01 | 0.00 | 129.57 | 129.57 | 01`
> * `2019-26110103 | 19-2611100110 | VIDEO DIGITAL | LIMA OESTE | COBRA | MO_PIN | 2019-12-28 | 4,168.50 | 453.50 | 4,622.00 | 01`
> * `2019-26110104 | 19-2611100113 | VIDEO DIGITAL | LIMA OESTE | COBRA | MO_PIN | 2019-12-28 | 4,367.00 | 475.09 | 4,842.09 | 01`

---

## 4. Columna ACCIÓN, Flujo de Edición de PTR y Disparo de Excesos

### 4.1 Componentes de la Columna ACCIÓN (AS IS vs TO BE)
En la grilla actual, la columna **ACCIÓN** presenta dos componentes:
1. **Componente de Cotización (Input en Blanco):**
   * *Diagnóstico AS IS:* Muestra un campo de texto en blanco disfuncional que no ejecuta ninguna acción operativa ni persiste cambios.
   * *Dictamen TO BE:* **Debe eliminarse por completo de la interfaz** por carecer de utilidad funcional y generar confusión operativa.
2. **Botón "Editar PTR":**
   * Botón de acción que redirige a la pantalla o modal de edición directa de la orden rechazada.

### 4.2 Pantalla Operativa "EDITAR PTR: [CÓDIGO_PTR]" (Estructura de Dos Tablas Vinculadas)

La pantalla de edición y reconfiguración de la orden presenta una estructura funcional idéntica a la pantalla de cotización de Planta Interna ([bandeja_cotizacion_pin.md](bandeja_cotizacion_pin.md) / `HU-FIJ-245`), basada en dos tablas vinculadas reactivamente (`assets/Editar PTR.png`):

1. **Tabla Superior (Catálogo de Actividades Disponibles):**
   * Dispone de buscador dinámico en tiempo real (`Buscar registros...`), selector de paginación (`5 Filas` por defecto) y herramientas utilitarias (impresión, pantalla completa y descarga).
   * Columnas: `ACTIVIDAD`, `BAREMO`, `COSTO KIT` y casilla `CHECK`.
   * **Regla de Interacción:** Al marcar la casilla `CHECK` de una actividad, esta se traslada automáticamente a la tabla inferior inicializándose con `CANTIDAD = 1`.

2. **Tabla Inferior (Desglose de Cotización de la PTR):**
   * Al acceder al módulo, esta tabla presenta precargadas las partidas que conformaban originalmente la orden rechazada.
   * Columnas: `PARTIDA`, `PRECIO`, `BAREMO`, `CANTIDAD` (campo numérico editable), `COSTO MO`, `PRECIO KIT`, `COSTO MAT`, `TOTAL` y `ACCIÓN` (ícono de tacho de basura en círculo rojo para remover la fila).
   * **Fila de Cierre al Pie:** Presenta a la izquierda el botón azul **`Guardar`** y a la derecha el consolidado general **`TOTAL:S/. [Importe Acumulado]`**.

### 4.3 Fórmulas Matemáticas de Recálculo Automático en Tiempo Real

Al ingresar o modificar el valor de cualquier celda en la columna `CANTIDAD`, el frontend computa de forma inmediata:

$$\text{COSTO MO} = \text{PRECIO} \times \text{BAREMO} \times \text{CANTIDAD}$$

$$\text{COSTO MAT} = \text{PRECIO KIT} \times \text{CANTIDAD}$$

$$\text{TOTAL} = \text{COSTO MO} + \text{COSTO MAT}$$

$$\text{TOTAL:S/.} = \sum \text{TOTAL}$$

> **Ejemplo de Cómputo Real en Producción (`assets/Sustento y comentario.png`):**  
> * Partida 1: `TECHNICAL SITE SURVEY RESIDENCIAL` | Precio: `45.77` | Baremo: `3` | Cantidad: `1` | Costo MO: `129.57` | Precio Kit: `0` | Costo MAT: `0.00` | Total: `129.57`.  
> * Partida 2 (Añadida): `AMPLIACION MDF` | Precio: `45.77` | Baremo: `11` | Cantidad: `4` | Costo MO: `2013.88` | Precio Kit: `2828.57` | Costo MAT: `11314.28` | Total: `13328.16`.  
> * **Importe Consolidado:** $\text{TOTAL:S/.} = 129.57 + 13328.16 = \mathbf{13457.73}$.

### 4.4 Modal Interactivo "SOLICITUD EXCESO" y Requisitos de Guardado

Al pulsar el botón **`Guardar`**, el sistema despliega el diálogo modal interactivo **"SOLICITUD EXCESO"** (`assets/Sustento y comentario.png`), el cual condiciona la persistencia de los cambios a dos requisitos obligatorios ([RN-FIJ-016](../../../../../01_glosario/reglas_negocio/fija.md)):

1. **Carga Obligatoria de Archivo de Sustento (`SUBIR EVIDENCIA EXCESO`):** El gestor debe adjuntar obligatoriamente el documento probatorio (en formato PDF, Excel, imagen, etc.) que justifique técnicamente la modificación de la orden rechazada.
2. **Comentario Técnico Obligatorio (`Ingresar Comentario...`):** Redacción detallada de las razones operativas del ajuste.
3. **Acciones del Modal:**
   * **Botón `Si, generar Solicitud!`:** Confirma y persiste los cambios en `ptr_planta_interna`, genera la Solicitud de Exceso en base de datos y registra la auditoría inmutable en `log_planobra`.
   * **Botón `Cancel`:** Cierra el modal y mantiene la pantalla de edición activa sin persistir transacciones.

### 4.5 Disparo Automático de "Solicitud de Exceso"
Al procesar exitosamente la confirmación en el modal:
* El sistema **genera y dispara de forma automática una Solicitud de Exceso** en el submódulo de **Bandeja de Excesos** (asociada al circuito de obras nuevas / certificación), imputando el incremento presupuestal resultante de la reconfiguración de partidas (`HU-FIJ-248`).

---

## 5. Análisis Crítico de Vacío Funcional y Dictamen Arquitectural (AS IS vs TO BE)

### 5.1 Problema de Integridad Operativa: Operación "Fuera de Flujo"
En el marco de la arquitectura empresarial Docs-as-Code y el gobierno del macro-flujo [planta_interna.md](planta_interna.md), la adición, retiro o modificación de partidas y costos debe ocurrir **exclusivamente en dos momentos formales y controlados**:
1. **Durante la Cotización de la Obra (Hitos 9.2 y 9.3):** Formulada por la EECC en la [Bandeja de Cotización PIN](bandeja_cotizacion_pin.md) y validada/dictaminada por el Gestor TDP en la [Bandeja de Aprobación PIN](bandeja_aprobacion_interna_pin.md).
2. **Durante la Liquidación de la Obra (Hitos 9.6 y 9.7):** Declarada por la EECC en la preliquidación manual y auditada por el Gestor TDP en la [Bandeja de Validación PIN](bandeja_validacion_pin.md).

> [!CAUTION] Ruptura del Modelo de Dominio (Operación Fuera de Flujo)
> La Bandeja de PO Rechazadas permite modificaciones arbitrarias de partidas en cualquier momento y sobre cualquier estado del Itemplan, saltándose las compuertas formales de control presupuestal y de segregación de funciones.

### 5.2 Vacío Funcional Crítico en Estados Avanzados (Riesgo de Orfandad)
El impacto de editar una PTR y disparar una Solicitud de Exceso varía radicalmente según el estado del Itemplan:

| Fase del Itemplan | Estados de la Obra | Comportamiento del Exceso | Impacto y Diagnóstico Funcional |
| :--- | :--- | :--- | :--- |
| **Estados Tempranos** | `Diseño`, `En Obra`, `Pre Liquidado` | La Solicitud de Exceso generada **puede ser tramitada y gestionada** administrativamente en la Bandeja de Excesos. | Operación viable administrativamente, aunque represente una vía paralela al flujo natural. |
| **Estados Avanzados / Finales** | `Terminado`, `En Certificación`, `Certificado` | La Solicitud de Exceso generada **NO se puede tramitar ni gestionar administrativamente**. | 🚨 **VACÍO FUNCIONAL CRÍTICO:** La solicitud queda en un estado **huérfano e inatendible**, desincronizando los montos contables del Itemplan, bloqueando la coherencia financiera en SAP y generando discrepancias con las Órdenes de Compra ya atendidas. |

### 5.3 Dictamen y Recomendaciones Arquitecturales para el TO BE

#### 🏆 Recomendación Primaria (Recomendada por Arquitectura CoE)
* **NO Migrar este Módulo al Modelo Objetivo (TO BE):**
  Este módulo debe ser **deprecado y retirado** del alcance de modernización en Angular 18+ y Spring Boot 3. Todo ajuste de partidas o montos debe canalizarse a través de los flujos normados de:
  * **Recotización en Rechazo:** Retorno formal a la [Bandeja de Cotización PIN](bandeja_cotizacion_pin.md).
  * **Ajuste en Liquidación:** Declaración en preliquidación auditada en [Bandeja de Validación PIN](bandeja_validacion_pin.md).
  * **Ampliaciones Formales:** Trámite de Adicionales debidamente gobernados con adenda contractual.

#### ⚠️ Recomendación Alternativa (En caso de exigencia ineludible del Negocio)
Si el negocio argumenta la indispensabilidad operativa de este mantenimiento de excepción, su implementación en el TO BE debe someterse a estrictas salvaguardas:
1. **Restricción RBAC Severa:** Acceso exclusivo a perfiles de Jefatura y Administrador de Seguridad (excluyendo terminantemente a contratas y gestores estándar).
2. **Bloqueo Inmutable por Estado (Anti-Orfandad):** Bloquear e impedir a nivel de frontend y backend cualquier edición de PTR si el Itemplan asociado se encuentra en estado `Terminado`, `En Certificación` o `Certificado`.
3. **Limpieza de UI:** Eliminar definitivamente el input en blanco disfuncional de la columna Acción.

---

## 6. Diagramas de Proceso e Interacción de Componentes (Mermaid Nativo)

### 6.1 Diagrama de Flujo Operativo y Vacío Funcional (Flowchart Mermaid)

```mermaid
flowchart TD
    subgraph Gestor ["1. Gestor TDP (Mantenimiento Excepcional)"]
        A(["🟢 Inicio: Mantenimiento de PTR Rechazada"])
        open_grid["🖥️ Acceder a Bandeja de Rechazadas (/bandejaRechazados)"]
        apply_filters["🎛️ Filtrar por Subproyecto, EECC, Zonal o Buscador"]
        view_table["📋 Visualizar Grilla (12 Columnas)"]
        btn_edit["✏️ Clic en 'Editar PTR'"]
    end

    subgraph Edicion ["2. Edición de Partidas y Guardado"]
        form_edit["📝 Pantalla / Modal de Edición de PTR: - Agregar Partidas / Eliminar Partidas / Modificar Cantidades MO y MAT"]
        req_attach["📎 Cargar Archivo de Sustento Obligatorio (Cualquier formato)"]
        req_comment["💬 Redactar Comentario Obligatorio"]
        btn_save["💾 Guardar Cambios en PTR"]
    end

    subgraph Excesos ["3. Disparo y Tramitación de Solicitud de Exceso"]
        gen_exceso["⚙️ Sistema Dispara Automáticamente 'Solicitud de Exceso'"]
        check_state{"¿En qué estado operativo se encuentra el Itemplan?"}
        
        flow_early["✅ Estados Tempranos: - Diseño, En Obra, Pre Liquidado"]
        tram_ok["📄 Exceso es gestionable y tramitado en Bandeja de Excesos"]
        end_ok(["🔴 Fin: PTR Actualizada y Exceso Tramitado"])
        
        flow_late["❌ Estados Avanzados / Finales: - Terminado, En Certificación, Certificado"]
        orphan_gap["🚨 VACÍO FUNCIONAL CRÍTICO: - Solicitud de Exceso queda HUÉRFANA e inatendible"]
        end_err(["⚠️ Fin con Inconsistencia Financiera y Bloqueo Contable"])
    end

    A --> open_grid
    open_grid --> apply_filters
    apply_filters --> view_table
    view_table --> btn_edit
    btn_edit --> form_edit
    form_edit --> req_attach
    req_attach --> req_comment
    req_comment --> btn_save
    btn_save --> gen_exceso
    gen_exceso --> check_state
    
    check_state -->|Temprano| flow_early
    flow_early --> tram_ok
    tram_ok --> end_ok
    
    check_state -->|Avanzado| flow_late
    flow_late --> orphan_gap
    orphan_gap --> end_err
```

### 6.2 Diagrama de Secuencia E2E (Sequence Diagram Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Gestor as Gestor de Integratel (TDP)
    participant UI as Consola Rechazadas (/bandejaRechazados)
    participant Core as HubLean Core Backend
    participant DB as Base de Datos (PostgreSQL)
    participant Exc as Bandeja de Excesos

    Gestor->>UI: Ingresa a Bandeja y aplica filtros
    UI->>Core: GET /api/v1/fija/planta-interna/rechazadas (filtros)
    Core->>DB: Consultar PTRs en estado rechazado (estado = '01' en ptr_planta_interna)
    DB-->>Core: Retorna registros (12 columnas)
    Core-->>UI: Devuelve set de datos
    UI-->>Gestor: Despliega grilla con botón "Editar PTR"

    Gestor->>UI: Clic en botón "Editar PTR"
    UI->>Core: GET /api/v1/fija/planta-interna/ptr/{ptr}/partidas
    Core->>DB: Consultar partidas, precios y baremos actuales
    DB-->>Core: Retorna partidas de la PTR
    Core-->>UI: Despliega formulario de edición

    Gestor->>UI: Agrega/elimina partidas, ajusta metrados, adjunta sustento y comentario
    Gestor->>UI: Pulsa "Guardar Cambios"
    UI->>Core: POST /api/v1/fija/planta-interna/ptr/{ptr}/guardar-con-exceso (multipart)
    Core->>DB: Actualizar partidas de la PTR y recalcular montos MO / MAT
    Core->>DB: Generar registro en solicitud_exceso
    Core->>DB: Registrar bitácora en log_planobra
    DB-->>Core: Confirmación transaccional
    Core->>Exc: Registrar solicitud en cola de excesos
    Core-->>UI: Confirmación de guardado y código de solicitud de exceso
    UI-->>Gestor: Muestra alerta de éxito y código generado
```

---

## 7. Reglas de Negocio Vinculadas

Las siguientes reglas del catálogo unificado (`01_glosario/reglas_negocio/fija.md`) aplican a la operativa de este módulo:

* **[RN-GLO-001](../../../../../01_glosario/reglas_negocio/globales.md) (Control de Acceso RBAC):** El acceso exige el **Permiso DB ID `103` (`Bandeja PO Rechazadas`)**, reservado estrictamente a perfiles de TDP.
* **[RN-GLO-002](../../../../../01_glosario/reglas_negocio/globales.md) (Trazabilidad y Auditoría Transaccional):** Toda modificación manual de partidas, adjunción de archivos y generación de excesos debe persistir estampa de tiempo, usuario gestor y justificación en `log_planobra`.
* **[RN-FIJ-001](../../../../../01_glosario/reglas_negocio/fija.md) (Validación de Itemplan):** La orden editada debe pertenecer a un Itemplan activo en el maestro de obras de Planta Interna.
* **[RN-FIJ-015](../../../../../01_glosario/reglas_negocio/fija.md) (Segmentación PIN):** Las PTRs intervenidas corresponden exclusivamente a tipología de Planta Interna (`idTipoPlanta = 2`).
* **[RN-FIJ-016](../../../../../01_glosario/reglas_negocio/fija.md) (Obligatoriedad de Sustento en Modificaciones):** Ninguna reconfiguración de partidas puede guardarse sin la carga obligatoria del archivo de sustento y comentario explicativo.
* **[RN-FIJ-017](../../../../../01_glosario/reglas_negocio/fija.md) (Inmutabilidad de Obras Cerradas - Salvaguarda TO BE):** Queda terminantemente prohibido generar solicitudes de exceso o editar PTRs en obras que hayan alcanzado los estados `Terminado`, `En Certificación` o `Certificado`.
* **[RN-FIJ-019](../../../../../01_glosario/reglas_negocio/fija.md) (Formulación de Totales):** El importe consolidado debe respetar estrictamente:
  $$\text{TOTAL} = \text{Valor MAT} + \text{Valor MO}$$

---

## 8. Desacoplamiento de Capacidades Funcionales (Historias de Usuario INVEST)

Para la modernización arquitectural, el módulo se descompone en 3 historias de usuario atómicas:

### 8.1 Catálogo de Capacidades del Módulo

#### Capacidad 1: Consulta y Filtrado Multicriterio de PTRs Rechazadas [`HU-FIJ-246`]
* **Propósito:** Proveer la interfaz reactiva para localizar y clasificar órdenes en estado rechazado mediante los 6 filtros superiores, buscador dinámico, paginación configurable ("15 Registros" por defecto) y eliminación del input en blanco disfuncional de la columna Acción.
* **Alcance UI/Backend:** Componentes de cabecera, grilla de 12 columnas limpia y endpoint GET optimizado.
* 📌 *Traza Legacy:* Reemplaza `C_bandeja_rechazadas::index`, `filtrarTablaRechazadas` y `V_bandeja_rechazadas.php`.

#### Capacidad 2: Edición de Partidas de PTR con Sustento y Comentario Obligatorio [`HU-FIJ-247`]
* **Propósito:** Proveer la interfaz de mantenimiento para agregar, retirar o ajustar metrados de Mano de Obra y Materiales, exigiendo de forma bloqueante la carga de un archivo de sustento y redacción de comentario antes de permitir el guardado.
* **Alcance UI/Backend:** Pantalla/modal de reconfiguración de partidas, validación multipart y persistencia de auditoría.
* 📌 *Traza Legacy:* Reemplaza los formularios de edición de PTR en el legacy.

#### Capacidad 3: Disparo de Solicitud de Exceso y Salvaguarda Anti-Orfandad [`HU-FIJ-248`]
* **Propósito:** Gestionar el disparo automático de la Solicitud de Exceso ante ajustes presupuestales e implementar la salvaguarda arquitectural que bloquea e impide la edición sobre obras en estados finales (`Terminado`, `En Certificación`, `Certificado`), evitando el vacío funcional de orfandad administrativa.
* **Alcance Backend:** Transacción de guardado, integración con módulo de excesos y compuerta lógica de validación de estado del Itemplan.
* 📌 *Traza Legacy:* Reemplaza la generación descontrolada de excesos en `C_bandeja_rechazadas.php`.

### 8.2 Criterios de Aceptación (Formato Gherkin BDD)

```gherkin
Característica: Mantenimiento y Edición Excepcional de PTRs Rechazadas

  Escenario: Filtrado de PTRs rechazadas y visualización limpia de grilla
    Dado que el Gestor de Integratel con Permiso DB 103 accede a la Bandeja de PTR Rechazadas
    Cuando aplica filtros por Subproyecto y Zonal
    Entonces el sistema despliega la tabla estructurada en 12 columnas con paginación de 15 registros por vista
    Y no muestra ningún input en blanco en la columna Acción
    Y presenta el botón operativo "Editar PTR".

  Escenario: Bloqueo de guardado por omisión de sustento o comentario
    Dado que el Gestor accede a la pantalla de edición de una PTR y ajusta metrados de mano de obra
    Cuando intenta presionar "Guardar Cambios" sin adjuntar archivo de sustento o sin ingresar un comentario
    Entonces el sistema bloquea el guardado e indica que ambos campos son obligatorios
    Y no persiste modificaciones ni genera solicitudes de exceso.

  Escenario: Salvaguarda To-Be: Bloqueo de edición sobre obras en estados avanzados
    Dado que el Gestor intenta editar una PTR perteneciente a un Itemplan en estado "Terminado" o "Certificado"
    Cuando pulsa la acción "Editar PTR"
    Entonces el sistema bloquea la operación emitiendo la excepción "MSG-FIJ-737: No se permite modificar PTRs en obras terminadas o en certificación"
    Y previene la generación de solicitudes de exceso huérfanas en la plataforma.
```

---

## 9. Control de Cambios y Versiones

| Versión | Fecha | Autor / Rol | Descripción de Modificaciones |
| :--- | :--- | :--- | :--- |
| `1.0.0` | 2026-09-25 | Equipo de Arquitectura CoE | Creación inicial de la especificación del flujo de Bandeja de PO Rechazadas PIN. |
| `2.0.0` | 2026-10-14 | Antigravity AI / Validador CoE | Reestructuración canónica completa a 8 secciones según SKILL.md. |
| `2.1.0` | 2026-11-05 | Antigravity AI / Analista Funcional | Actualización y formalización integral con base en pruebas funcionales reales y análisis arquitectural crítico: formalización del rol Gestor TDP exclusivo (mantenimiento técnico excepcional fuera de flujo); especificación de los 6 filtros superiores, buscador rápido y grilla de 12 columnas con paginación de 15 registros; dictamen To-Be de eliminación del input disfuncional en blanco de la columna Acción; detalle de la operativa de edición de partidas y guardado con carga obligatoria de archivo y comentario; formalización del disparo automático de Solicitud de Exceso; documentación del **vacío funcional crítico de orfandad administrativa en estados avanzados (`Terminado`, `En Certificación`, `Certificado`)**; y formulación del Dictamen Arquitectural To-Be (Recomendación Primaria de no migración vs Recomendación Alternativa con salvaguarda severa anti-orfandad). |
| `2.2.0` | 2026-11-06 | Antigravity AI / Analista Funcional | Homologación detallada con evidencias reales de producción (`assets/Bandeja PTR Rechazadas.png`): reorganización de los 6 filtros superiores en matriz 2x3 (`SUB PROYECTO`, `EECC`, `ZONAL` / `MES PREVISTO EJECUCION`, `AREA`, `USUARIO`); alineación exacta de cabeceras de tabla (`ITEM PLAN`, `SUB PROY`, `DES. AREA`, `FEC. PREVISTA`, `VALOR MAT`, `VALOR MO`, `TOTAL`, `ESTADO`); formalización de la directiva de normalización del campo ESTADO (código crudo `01` en As-Is vs insignia reactiva `RECHAZADA` / `bdgEstadoPtr` en To-Be); e incorporación de registros representativos de producción. |
| `2.3.0` | 2026-11-11 | Antigravity AI / Analista Funcional | Alineación con `planta_interna.md`: corrección del código SQL de filtro de PTR rechazada en diagrama de secuencia (`estado = '01'`) y precisión explícita de que `RECHAZADA` aplica exclusivamente a la entidad PTR/PO (`ptr_planta_interna`), no al Itemplan. |
