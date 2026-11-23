# HU-MAS-074: Asignación y Ajuste Interactivo de Margen de Maniobra Presupuestal por PEP
## Especificación Funcional

---

## 1. Declaración de la Historia y Propósito de Negocio

### 1.1 Declaración Formal de Requerimiento
* **Como:** Analista GETEC o Supervisor Financiero de Más Despliegue,
* **Quiero:** Abrir un diálogo modal interactivo para ingresar o modificar el importe de Margen de Maniobra de un elemento PEP 1 específico, previsualizando el recálculo dinámico del Saldo Proyectado ($\text{Saldo Disponible SAP} + \text{Margen}$) y confirmando su persistencia en la base de datos,
* **Para:** Flexibilizar de forma gobernada el techo de autorización para obras de capitalización CAPEX ante desviaciones técnicas menores o cotizaciones de emergencia, evitando bloqueos operativos inmediatos en la validación de órdenes de compra.

### 1.2 Propósito Estratégico y Justificación de Negocio
En la ejecución de proyectos de inversión (CAPEX), la rigidez de los saldos reportados en las transacciones WBS de SAP PS puede provocar detenciones operativas no planificadas al momento de emitir órdenes de compra de montos ligeramente superiores al saldo disponible neto.

La asignación de Margen de Maniobra provee una herramienta de gestión financiera controlada que amplía temporalmente la capacidad de gasto del elemento PEP 1 en el sistema de gestión de obras de Más Despliegue. Esta funcionalidad permite que las cotizaciones urgentes continúen su flujo normal sin desvíos inmediatos a quiebre presupuestal, manteniendo la trazabilidad y la debida autorización de Finanzas.

---

## 2. Alcance Operativo y Bounded Context

### 2.1 Bounded Context y Dominio
* **Dominio Funcional:** Más Despliegue (`mas_despliegue`).
* **Subdominio / Bounded Context:** Administrativo / Presupuesto y Finanzas CAPEX (`presupuesto`).
* **Módulo Operativo:** Margen PEP y Saldos SAP (`margen_pep`).
* **Flujo Maestro:** `FLUJO-MAS-ADM-PRE-MARGEN-PEP` (Margen PEP y Monitoreo de Saldos SAP).

### 2.2 Fronteras del Alcance (In Scope / Out of Scope)
* **Dentro del Alcance (In Scope):**
  * Diálogo modal interactivo para captura del importe de Margen de Maniobra en Soles (PEN).
  * Validación reactiva de entrada monetaria numérica no negativa ($\ge 0$).
  * Previsualización dinámica en tiempo real de la suma: Saldo Proyectado = Saldo Disponible SAP + Margen.
  * Diálogo de confirmación explícita antes de enviar la transacción.
  * Persistencia atómica del margen y actualización inmediata del techo presupuestal.
  * Notificación visual de éxito y actualización de la fila en la consola de supervisión.
* **Fuera del Alcance (Out of Scope):**
  * Reclasificación o asignación de la categoría/tipo de margen (gobernado en `HU-MAS-075`).
  * Consulta general y supervisión multidimensional de la grilla (gobernado en `HU-MAS-073`).
  * Creación o alta inicial de bolsas PEP 1 en el catálogo (atendido en `HU-MAS-049`).
  * Modificación de partidas de gasto operativo OPEX.

---

## 3. Desglose Exhaustivo de Componentes de Interfaz

### 3.1 Estándar de Controles UI
La interfaz adopta la nomenclatura canónica y controles estándar:

| Identificador Control | Tipo de Elemento UI | ¿Obligatorio? | Función Operativa | Comportamiento y Validación |
| :--- | :--- | :---: | :--- | :--- |
| `mdlAddMargenPep` | Diálogo Modal | **Sí** | Contenedor emergente de asignación de margen de maniobra. | Bloquea backdrop; cierre mediante Cancelar o tecla Escape. |
| `frmAddMargenPep` | Formulario Reactivo | **Sí** | Gestiona los estados y validaciones del campo de margen. | Inhabilita el botón Guardar si el valor es inválido o negativo. |
| `lblModalPep1` | Etiqueta Informativa | **Sí** | Muestra el código del elemento PEP 1 seleccionado. | Texto destacado monospace (ej. `P-2026-001`). |
| `lblModalSaldoDisponibleSap` | Etiqueta Monetaria | **Sí** | Muestra el saldo disponible neto reportado por SAP WBS. | Moneda `S/ #,##0.00`. |
| `txtModalMontoMargen` | Entrada Numérica | **Sí** | Captura el importe de tolerancia financiera en Soles. | Máscara monetaria de 2 decimales; valor numérico obligatorio $\ge 0$. |
| `lblModalSaldoProyectadoCalculado` | Etiqueta Dinámica | **Sí** | Exhibe en caliente la suma: Disponible SAP + Margen. | Recálculo reactivo en tiempo real al tipear. |
| `dlgConfirmarMargenPep` | Diálogo Confirmación | **Sí** | Solicita confirmación expresa antes de enviar los datos. | Mensaje `MSG-MAS-CNF-074` con opciones Aceptar / Cancelar. |
| `btnGuardarMargenPep` | Botón Principal | **Sí** | Inicia el proceso de confirmación y guardado. | Deshabilitado si el monto es negativo o el formulario es inválido. |
| `btnCancelarMargenPep` | Botón Secundario | **No** | Cierra el diálogo modal sin almacenar cambios. | Descarta modificaciones y retorna a la consola previa. |
| `lblErrorMontoInvalido` | Etiqueta de Error | **No** | Alerta visual ante importes no numéricos o negativos. | Texto rojo bajo la caja de entrada (`MSG-MAS-ERR-074`). |
| `spnGuardandoMargenPep` | Indicador de Progreso | **No** | Informa el procesamiento de guardado asíncrono. | Spinner visual sobre el botón Guardar durante la llamada remota. |
| `tstResultadoMargenPep` | Notificación Toast | **No** | Despliega notificaciones de éxito o advertencias del sistema. | Toast temporal en la esquina superior derecha (`MSG-MAS-SUC-074`). |

---

## 4. Reglas de Negocio Oficiales y Mensajería del Sistema

### 4.1 Catálogo de Reglas de Negocio (SSOT)
* **`RN-MAS-010` (Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX):**  
  El Margen de Maniobra rige de forma exclusiva sobre bolsas presupuestales de proyectos de inversión CAPEX. Queda prohibido aplicar márgenes de maniobra sobre partidas operativas OPEX.
* **`RN-MAS-013` (Gobernanza de Bolsas Presupuestales y Techo Proyectado):**  
  El importe del margen de maniobra debe ser un valor numérico mayor o igual a cero ($\ge 0$). El nuevo saldo disponible proyectado se actualiza de forma inmediata conforme a la fórmula oficial:
  $$\text{Saldo Proyectado} = \text{Saldo Disponible SAP} + \text{Margen de Maniobra}$$
* **`RN-MAS-022` (Validación de Disponibilidad Presupuestal en Tiempo Real):**  
  El saldo resultante proyectado se utiliza de inmediato por el motor de aprobación de obras para admitir cotizaciones y atenciones de OC que se encuentren dentro del nuevo margen tolerado.
* **`RN-GLO-001` (Auditoría Inmutable de Transacciones):**  
  Toda asignación o modificación de margen registra el timestamp del servidor y el identificador del usuario responsable.
* **`RN-GLO-002` (Prerrequisito de Autenticación y Rol Activo RBAC/JWT):**  
  Exige perfil autorizado (`ROLE_ANALISTA_GETEC`, `ROLE_SUPERVISOR_FINANZAS`, `ROLE_ADMINISTRADOR`) con permisos explícitos de escritura presupuestal.

### 4.2 Mensajería Oficial del Sistema
* `MSG-MAS-SUC-074`: *"Margen de maniobra registrado exitosamente para el elemento PEP {pep1}."*  
  *Tipo:* Notificación Toast Verde (Éxito).
* `MSG-MAS-CNF-074`: *"¿Está seguro de asignar un margen de maniobra de S/ {margen} al elemento PEP {pep1}?"*  
  *Tipo:* Diálogo Modal de Confirmación.
* `MSG-MAS-MAR-001`: *"Su sesión ha caducado, actualizar la página."*  
  *Tipo:* Alerta de Sesión (Seguridad).
* `MSG-MAS-MAR-002`: *"Acceso denegado: no cuenta con privilegios para configurar Margen PEP."*  
  *Tipo:* Alerta de Autorización (Seguridad).
* `MSG-MAS-MAR-003`: *"Error al registrar el margen de maniobra."*  
  *Tipo:* Notificación de Error Interno.
* `MSG-MAS-ERR-074`: *"El monto de margen de maniobra debe ser un valor numérico mayor o igual a cero."*  
  *Tipo:* Alerta de Validación de Entrada.

---

## 5. Flujo Operativo y Navegación Paso a Paso

```mermaid
flowchart TD
    subgraph Paso1 ["Paso 1: Disparo y Carga del Modal"]
        A(["🟢 Clic en Icono Margen (HU-MAS-073)"]) --> B{"❓ ¿Usuario con Scope Write?"}
        B -- "No" --> C["🔴 Error MSG-MAS-MAR-002"]
        B -- "Sí" --> D["Cargar Modal mdlAddMargenPep"]
        D --> E["Exhibir PEP1 y Saldo Disponible SAP"]
    end

    subgraph Paso2 ["Paso 2: Captura y Recálculo Dinámico"]
        E --> F["Digitar Monto de Margen en txtModalMontoMargen"]
        F --> G{"❓ ¿Valor Numérico >= 0?"}
        G -- "No" --> H["⚠️ Alerta MSG-MAS-ERR-074 y Deshabilitar Guardar"]
        H --> F
        G -- "Sí" --> I["🧮 Recalcular: Saldo Proyectado = Disponible SAP + Margen"]
        I --> J["Actualizar Etiqueta lblModalSaldoProyectadoCalculado"]
    end

    subgraph Paso3 ["Paso 3: Confirmación y Persistencia"]
        J --> K["Clic en Guardar (btnGuardarMargenPep)"]
        K --> L{"❓ ¿Confirmar en dlgConfirmarMargenPep?"}
        L -- "No" --> M["Retornar a Modal"]
        M --> F
        L -- "Sí" --> N["Persistir Margen en Servidor"]
        N --> O["✅ Emitir Toast MSG-MAS-SUC-074"]
        O --> P["Cerrar Modal y Refrescar Grilla HU-MAS-073"]
    end

    P --> Q(["🔴 Fin: Margen Actualizado"])
```

---

## 6. Casos de Uso y Matriz de Interacciones

### 6.1 Matriz de Casos de Uso
| Caso de Uso | Disparador | Actores | Flujo Principal | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01: Apertura de Modal de Margen** | Clic en icono de margen en una fila de `HU-MAS-073`. | Analista GETEC / Supervisor Finanzas | Validación de permisos y despliegue del modal con datos precargados. | Modal visible con el código PEP y saldo disponible actual. |
| **CU-02: Recálculo en Caliente** | Modificación del importe en `txtModalMontoMargen`. | Analista GETEC / Supervisor Finanzas | Cálculo reactivo de la suma del saldo disponible más el margen digitado. | Etiqueta de saldo proyectado actualizada al instante. |
| **CU-03: Asignación Exitosa de Margen** | Clic en "Guardar" y confirmación en diálogo. | Analista GETEC / Supervisor Finanzas | Envío de datos, persistencia en base de datos y cierre de modal. | Toast verde `MSG-MAS-SUC-074` y grilla principal actualizada. |
| **CU-04: Ajuste a Cero (Eliminación de Margen)** | Ingreso de valor `0.00` y confirmación. | Analista GETEC / Supervisor Finanzas | Actualización del margen a cero, igualando saldo proyectado a disponible. | Margen restablecido a cero con éxito. |
| **CU-05: Validación de Monto Negativo** | Ingreso de valor `-500.00` o letras. | Analista GETEC / Supervisor Finanzas | Detección inmediata de valor inválido. | Alerta `MSG-MAS-ERR-074` y botón Guardar bloqueado. |

---

## 7. Criterios de Aceptación BDD (Gherkin Exhaustivos)

```gherkin
@HU-MAS-074 @smoke @happy_path
Escenario: Asignación exitosa de nuevo margen de maniobra para elemento PEP 1
  Dado que el analista con rol "ROLE_ANALISTA_GETEC" y permisos de escritura está autenticado
  Y abrió el modal "mdlAddMargenPep" para el PEP "P-2026-001" con saldo disponible SAP de S/ 10,000.00
  Cuando ingresa el monto "5000.00" en "txtModalMontoMargen"
  Entonces el sistema calcula reactivamente el saldo proyectado en "S/ 15,000.00" en "lblModalSaldoProyectadoCalculado"
  Cuando presiona el botón "btnGuardarMargenPep" y confirma el diálogo "dlgConfirmarMargenPep"
  Entonces el sistema persiste el nuevo margen de tolerancia
  Y cierra el diálogo modal
  Y despliega la notificación toast de éxito "MSG-MAS-SUC-074"
  Y la consola principal actualiza la columna MARGEN y DISP. PROYECTADO reflejando los nuevos valores

@HU-MAS-074 @happy_path @update
Escenario: Reducción o puesta a cero del margen de maniobra
  Dado que un elemento PEP cuenta con un margen previo asignado de S/ 8,000.00
  Cuando el analista abre el modal, digita "0.00" en el campo de margen y confirma la operación
  Entonces el sistema actualiza el registro fijando el margen en cero
  Y el saldo proyectado queda igualado al saldo disponible en SAP
  Y emite la confirmación oficial de éxito "MSG-MAS-SUC-074"

@HU-MAS-074 @negative @validation
Escenario: Bloqueo de guardado por ingreso de monto negativo o texto alfabético
  Dado que el analista tiene abierto el modal "mdlAddMargenPep"
  Cuando ingresa un valor negativo "-2500" o caracteres de texto en "txtModalMontoMargen"
  Entonces el control resalta el error reactivo en pantalla
  Y muestra la advertencia "MSG-MAS-ERR-074"
  Y mantiene deshabilitado el botón "btnGuardarMargenPep"

@HU-MAS-074 @alternative @cancel
Escenario: Cancelación voluntaria del ajuste de margen sin almacenar modificaciones
  Dado que el analista modificó el importe de margen en el modal
  Cuando presiona el botón "btnCancelarMargenPep" o la tecla Escape
  Entonces el diálogo se cierra de forma inmediata
  Y no se aplica ninguna modificación en la base de datos, preservando el margen anterior
```

---

## 8. Matriz de Trazabilidad y Dependencias

| Elemento Origen | Identificador | Relación Funcional | Impacto |
| :--- | :--- | :--- | :--- |
| **Épica Padre** | `HL-134` | Marco institucional de mantenimiento presupuestal. | Agrupación estratégica. |
| **Historia Antecesora** | `HU-MAS-073` | Consola de Consulta y Supervisión de Saldos SAP por PEP. | Provee el contexto de origen y el disparador de acción. |
| **Historia Hermana** | `HU-MAS-075` | Clasificación y Tipificación de Margen PEP. | Atiende la asignación de categorías para elementos sin tipo. |
| **Proceso Impactado** | `Bandeja Validación` | Validación y emisión de órdenes de compra CAPEX. | Utiliza el saldo proyectado para evaluar autorización de OCs. |
| **Regla de Negocio** | `RN-MAS-013` | Gobernanza de Bolsas y Saldo Proyectado. | Rige el cálculo matemático de tolerancia presupuestal. |

---

## 9. Supuestos de Negocio y Precondiciones

1. **Precondición de Consola:** El elemento PEP 1 debe existir previamente en el catálogo de bolsas de Más Despliegue.
2. **Autorización Financiera:** El ingreso de margen se reserva estrictamente a analistas y supervisores con atribuciones de gestión presupuestal.
3. **Moneda y Precisión:** Las cifras monetarias se operan en Soles (PEN) con dos decimales de precisión.

---

## 10. Criterios de Calidad y Definición de Terminado (DoD Funcional)

* [x] Redacción 100% orientada al negocio, sin mención a tablas físicas, código SQL, JPA o DDL.
* [x] Controles UI estandarizados con nomenclatura canónica (`mdl`, `frm`, `lbl`, `txt`, `btn`, `dlg`, `spn`, `tst`).
* [x] Escenarios BDD Gherkin que contemplan flujos felices, ajustes a cero, validaciones de montos negativos y cancelaciones.
* [x] Trazabilidad bidireccional formal con la consola de supervisión `HU-MAS-073`.
* [x] Resguardo estricto del dominio Más Despliegue (`mas_despliegue`).

