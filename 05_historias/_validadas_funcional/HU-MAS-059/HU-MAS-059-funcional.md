# Historia de Usuario HU-MAS-059: Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad

---

## 1. Resumen Ejecutivo y Metadatos

| Atributo | Detalle |
| :--- | :--- |
| **Código de Historia** | `HU-MAS-059` |
| **Título** | Registro Unitario Interactivo de Combinatoria Contable OPEX con Validación de Unicidad |
| **Épica Madre** | `HL-134` (Gestión Administrativa de Órdenes de Compra y Finanzas CAPEX/OPEX) |
| **Módulo Funcional** | Administrativo / Presupuesto y Finanzas OPEX / Combinatorias Contables |
| **Dominio / Bounded Context** | `mas_despliegue` (Subdominio: Presupuesto y Gestión Contable OPEX) |
| **Actores Principales** | Analista GETEC, Supervisor Financiero OPEX, Administrador de Sistema |
| **Flujo de Negocio** | `FLUJO-MAS-ADM-PRE-COMBINATORIA` (`02_contexto/flujos/mas_despliegue/administrativo/linea_opex_combinatoria.md`) |
| **Complejidad / Estimación** | Media / **8.00 Story Points** (24 horas ideales) |
| **Estado** | `Validado Funcional` |
| **Historial de Versiones** | 1.0.0 (Migración Cloud Nativa Spring Boot 3 / AWS Aurora PostgreSQL) |

### 1.1. Contexto de Negocio
En la gestión presupuestaria de Más Despliegue, las actividades operativas no capitalizables (**OPEX**) requieren ser imputadas contablemente a una terna estructurada y homologada ante SAP FI/CO. Cuando surgen nuevos contratos de mantenimiento, aperturas de centros de gestión o nuevas líneas de soporte de red, es necesario dar de alta de forma ágil y unitaria combinatorias contables individuales sin necesidad de preparar un archivo masivo.

Esta historia de usuario provee la ventana modal interactiva que guía al analista de GETEC en la captura de los tres componentes mandatorios de la imputación: Centro de Costos (**CECO**), **Cuenta Contable** y **Área Funcional**. El componente valida en caliente los formatos y restricciones de longitud, garantiza que la terna no se encuentre duplicada en el catálogo maestro y activa inmediatamente la combinatoria en estado operativo para su asignación a subproyectos y contratos marco.

---

## 2. Descripción de la Historia de Usuario

### 2.1. Formato Estándar Ágil
```text
COMO:    Analista GETEC o Supervisor Financiero OPEX con privilegios de gestión presupuestal,
QUIERO:  Abrir una ventana modal interactiva para ingresar y registrar una nueva combinatoria contable compuesta por Centro de Costos (CECO), Cuenta Contable y Área Funcional,
PARA:    Habilitar nuevas imputaciones de gasto operativo en el catálogo maestro, asegurando que la terna no exista previamente y evitando inconsistencias en la emisión de órdenes de compra en SAP ERP.
```

### 2.2. Criterios Generales de Éxito
- **Modal Interactivo Asistido:** Ventana emergente con foco automático y validaciones en caliente sobre cada campo.
- **Validación Sintáctica Estricta:**
  - `CECO`: Código alfanumérico sin espacios en blanco ni caracteres especiales (3 a 30 caracteres).
  - `Cuenta Contable`: Código numérico estricto de 6 a 10 dígitos.
  - `Área Funcional`: Código alfanumérico corporativo normalizado a mayúsculas.
- **Auditoría de No Duplicidad (`RN-MAS-022`):** El sistema verifica que la combinación exacta de `CECO + Cuenta + Área Funcional` no exista previamente en el catálogo. Ante colisión, emite una alerta clara (`MSG-MAS-CMB-002`) manteniendo el modal abierto para corrección.
- **Auditoría Inmutable (`RN-GLO-001`):** Se asocia automáticamente el usuario autenticado y la fecha/hora de creación del sistema.
- **Sincronización Reactiva:** Al completar el registro exitoso, el modal se cierra, se despliega una notificación de confirmación (`MSG-MAS-SUC-059`) y la grilla principal del catálogo refresca su listado en caliente.

---

## 3. Reglas de Negocio Aplicables

| Código | Nombre de la Regla | Descripción y Comportamiento Funcional |
| :--- | :--- | :--- |
| **RN-MAS-010** | Imputación Presupuestaria Condicional y Excluyente OPEX vs CAPEX | La combinatoria contable representa una imputación pura de gasto operativo ante SAP FI/CO. Se exige de forma obligatoria la presencia de los tres atributos contables (`CECO`, `Cuenta`, `Área Funcional`). |
| **RN-MAS-022** | Validación Presupuestal OPEX y Clave Única de Combinatoria | El sistema audita la unicidad de la terna contable. Se prohíbe el registro de combinaciones de `CECO`, `Cuenta` y `Área Funcional` que ya se encuentren registradas en el catálogo. La colisión emite `MSG-MAS-CMB-002`. |
| **RN-GLO-001** | Auditoría Inmutable | Todo nuevo registro persiste de forma automática e inalterable el identificador del usuario creador (`id_usuario_registro`), el timestamp del servidor (`fecha_registro`) y el estado inicial activo (`estado = 1`). |
| **RN-GLO-002** | Prerrequisito de Autenticación y Rol Activo RBAC/JWT | Exige sesión activa y pertenencia a roles autorizados con permisos de creación de combinatorias contables. |

---

## 4. Diagrama de Flujo Funcional del Proceso

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Clic en '+ Nueva Combinatoria'"]) --> AbreModal["Abrir Modal mdlRegistroCombinatoria"]
    AbreModal --> FocoCeco["Foco automático en campo CECO"]
    
    FocoCeco --> IngresoDatos["Gestor completa CECO, Cuenta Contable y Área Funcional"]
    IngresoDatos --> ValidaFormulario{"¿Datos válidos?<br>(CECO alfanum, Cuenta 6-10 dig,<br>Área Funcional alfanum)"}
    
    ValidaFormulario -- No --> MuestraErrorFront["Resaltar campos inválidos en rojo y desactivar botón Guardar"]
    MuestraErrorFront --> IngresoDatos
    
    ValidaFormulario -- Sí --> HabilitaGuardar["Habilitar botón 'Guardar Combinatoria'"]
    HabilitaGuardar --> ClicGuardar["Clic en 'Guardar'"]
    
    ClicGuardar --> ActivaSpinner["Mostrar spinner y deshabilitar botón para evitar doble clic"]
    ActivaSpinner --> EnvioBackend["Enviar solicitud de registro"]
    
    EnvioBackend --> ValidaUnicidad{"¿Terna contable ya existe en catálogo?"}
    
    ValidaUnicidad -- Sí --> MuestraAlertaDuplicidad["Mostrar Alerta: MSG-MAS-CMB-002<br>'La combinatoria contable ingresada ya existe'"]
    MuestraAlertaDuplicidad --> IngresoDatos

    ValidaUnicidad -- No --> Persistencia["Registrar Combinatoria en estado ACTIVO con autoría y fecha"]
    Persistencia --> CierraModal["Cerrar Diálogo Modal"]
    CierraModal --> MuestraToast["Emitir Toast de Éxito MSG-MAS-SUC-059"]
    MuestraToast --> RefrescaGrilla["Recargar Grilla del Catálogo Principal"]
    RefrescaGrilla --> FinExito(["🟢 Fin: Combinatoria Lista para Asignación OPEX"])
```

---

## 5. Especificación de la Interfaz de Usuario (UI/UX Funcional)

### 5.1. Estructura y Navegación
- **Invocación:** Botón `btnAbrirModalRegistro` ("+ Nueva Combinatoria") en la barra de herramientas de la consola principal `/presupuesto/linea-opex/combinatorias`.
- **Componente:** Diálogo modal centrado con backdrop opaco (`mdlRegistroCombinatoria`).

### 5.2. Componentes del Formulario Modal

#### A. Cabecera del Modal
- **Título:** *"Nueva Combinatoria Contable OPEX"*.
- **Subtítulo:** *"Ingrese los parámetros de la terna contable para habilitar imputaciones de gasto operativo en SAP"*.
- **Botón de Cierre (X):** Permite cerrar el modal descartando cambios.

#### B. Campos del Formulario (`frmRegistroCombinatoria`)
1. **Centro de Costos (`txtCeco`):**
   - Etiqueta: `Centro de Costos (CECO) *`
   - Placeholder: `Ej. PEN100100`
   - Reglas: Obligatorio, longitud de 3 a 30 caracteres alfanuméricos, sin espacios intermedios.
   - Ayuda visual: Mensaje contextual *"Código SAP de la unidad de costo"*.
2. **Cuenta Contable (`txtCuentaContable`):**
   - Etiqueta: `Cuenta Contable *`
   - Placeholder: `Ej. 601101`
   - Reglas: Obligatorio, numérico estricto de 6 a 10 dígitos. Bloqueo en caliente ante caracteres no numéricos.
   - Ayuda visual: Mensaje contextual *"Cuenta de pérdidas y ganancias de gasto corriente"*.
3. **Área Funcional (`txtAreaFuncional`):**
   - Etiqueta: `Área Funcional *`
   - Placeholder: `Ej. F001`
   - Reglas: Obligatorio, alfanumérico de 2 a 30 caracteres. Se auto-transforma a mayúsculas conforme el usuario escribe.
   - Ayuda visual: Mensaje contextual *"Dimensión funcional contable en SAP FI/CO"*.

#### C. Bloque de Alertas y Notificaciones en Modal
- **`lblErrorDuplicidad`:** Mensaje de advertencia destacado en caja roja que se visualiza si el backend reporta duplicidad (`MSG-MAS-CMB-002: La combinatoria contable ingresada ya existe`). El modal no se cierra y permite editar los campos.

#### D. Pie de Diálogo y Botones de Acción
- **Botón `btnCancelarRegistro`:** Descarte voluntario. Cierra la ventana modal sin enviar datos ni mutar el catálogo.
- **Botón `btnGuardarCombinatoria`:**
  - Estado: Inactivo (deshabilitado) mientras alguno de los tres campos obligatorios no cumpla con su formato.
  - Al pulsar: Activa el spinner `spnGuardandoCombinatoria` e inhabilita clics repetitivos.

---

## 6. Catálogo de Mensajes Funcionales del Sistema

| Código de Mensaje | Tipo | Texto Oficial del Mensaje | Causa / Contexto Funcional |
| :--- | :--- | :--- | :--- |
| `MSG-MAS-SUC-059` | Éxito | *Combinatoria contable OPEX registrada exitosamente.* | Toast emergente tras la persistencia satisfactoria en el catálogo. |
| `MSG-MAS-CMB-002` | Error | *La combinatoria contable ingresada ya existe.* | Alerta en el modal al intentar registrar una terna idéntica a una existente (`RN-MAS-022`). |
| `MSG-MAS-ERR-059` | Error | *Debe completar todos los campos obligatorios con formatos contables válidos.* | Mensaje en formulario cuando se intenta forzar el guardado con datos erróneos. |
| `MSG-MAS-CNF-059` | Confirmación | *¿Está seguro de registrar la combinatoria contable CECO: {ceco}, Cuenta: {cuenta}, Área Funcional: {area_funcional}?* | Modal de confirmación previa si aplica. |

---

## 7. Escenarios de Aceptación BDD (Cucumber / Gherkin)

### Escenario 1: Registro exitoso de una nueva combinatoria contable OPEX (Camino Feliz)
```gherkin
Característica: Registro unitario interactivo de combinatoria contable OPEX
  Como Analista GETEC
  Quiero ingresar una nueva combinatoria contable en una ventana modal
  Para habilitar imputaciones de gasto operativo en Más Despliegue

  Escenario: Registro exitoso con terna contable válida e inexistente
    Dado que el analista con rol "ROLE_ANALISTA_GETEC" está autenticado con permisos de presupuesto OPEX
    Y abrió el modal de registro "mdlRegistroCombinatoria"
    Cuando ingresa el CECO "PEN100100", la Cuenta "601101" y el Área Funcional "F001"
    Y presiona el botón "btnGuardarCombinatoria"
    Entonces el sistema valida que la terna contable no existe previamente
    Y persiste la combinatoria en el catálogo en estado "ACTIVO"
    Y cierra automáticamente la ventana modal
    Y despliega el toast de confirmación "MSG-MAS-SUC-059: Combinatoria contable OPEX registrada exitosamente"
    Y refresca la grilla principal mostrando el nuevo registro en la primera fila
```

### Escenario 2: Bloqueo de registro por clave contable duplicada (Vulneración RN-MAS-022)
```gherkin
  Escenario: Rechazo de inserción por combinatoria ya existente
    Dado que en el catálogo ya existe una combinatoria con CECO "PEN100100", Cuenta "601101" y Área Funcional "F001"
    Cuando el usuario ingresa exactamente los mismos valores en el formulario modal
    Y presiona "btnGuardarCombinatoria"
    Entonces el sistema detecta la colisión de unicidad
    Y mantiene la ventana modal abierta
    Y despliega la alerta "MSG-MAS-CMB-002: La combinatoria contable ingresada ya existe"
    Y permite al analista modificar los campos sin perder la información digitada
```

### Escenario 3: Bloqueo reactivo por campos incompletos o formato no numérico
```gherkin
  Escenario: Formulario inactivo ante datos incompletos
    Dado que el usuario abrió el modal de registro
    Cuando ingresa el CECO "PEN100200" pero deja la Cuenta Contable en blanco
    Entonces el botón "btnGuardarCombinatoria" permanece deshabilitado
    Y el campo de Cuenta Contable muestra el mensaje de error "La Cuenta Contable es obligatoria"
```

### Escenario 4: Cancelación del registro sin impacto en catálogo
```gherkin
  Escenario: Cierre voluntario del modal sin guardar
    Dado que el usuario completó datos parciales en el modal de registro
    Cuando presiona el botón "btnCancelarRegistro" o la tecla Escape
    Entonces el modal se cierra inmediatamente
    Y ningún cambio es aplicado al catálogo de combinatorias contables
```

---

## 8. Matriz de Trazabilidad de Requerimientos (RTM)

| ID Caso de Prueba | Escenario Evaluado | Regla Validada | Resultado Esperado | Severidad |
| :--- | :--- | :--- | :--- | :--- |
| **TC-MAS-059-01** | Registro de combinatoria válida e inexistente | RN-MAS-010, RN-MAS-022 | Inserción en catálogo con estado ACTIVO y emisión de `MSG-MAS-SUC-059` | Crítica |
| **TC-MAS-059-02** | Registro de combinatoria duplicada | RN-MAS-022 | Bloqueo con alerta `MSG-MAS-CMB-002` manteniendo modal abierto | Crítica |
| **TC-MAS-059-03** | Validación de Cuenta Contable no numérica | Integridad | Formulario inválido y bloqueo de caracteres no numéricos | Alta |
| **TC-MAS-059-04** | Normalización de mayúsculas en CECO y Área Funcional | Calidad Datos | Auto-conversión a mayúsculas en tiempo de captura | Media |
| **TC-MAS-059-05** | Trazabilidad inmutable de usuario creador | RN-GLO-001 | Registro asocia username autenticado de sesión | Alta |
| **TC-MAS-059-06** | Intento de guardado sin privilegios RBAC | RN-GLO-002 | Botón no visible o rechazo de autorización | Crítica |
| **TC-MAS-059-07** | Cancelación voluntaria del formulario | Usabilidad | Cierre de modal sin alteración del catálogo | Menor |

---

## 9. Consideraciones Operativas y Supuestos de Negocio

### 9.1. Supuestos Operativos
1. **Inmediatez de Disponibilidad:** Una vez guardada la combinatoria en el catálogo, queda inmediatamente disponible para ser seleccionada en los desplegables de configuración de líneas presupuestarias OPEX (`HU-MAS-061`).
2. **Inmutabilidad de la Clave:** Una vez registrada una combinatoria contable, sus tres atributos (`CECO`, `Cuenta`, `Área Funcional`) no son editables; en caso de error, el registro debe inactivarse y generarse una nueva terna.
3. **Consistencia con SAP:** El analista es responsable de asegurar que el CECO y Cuenta Contable existan activamente en el plan contable maestro de SAP antes de su registro.

### 9.2. Dependencias con Otras Historias
- **Predecesora:**
  - `HU-MAS-058`: Consola de Consulta y Visualización del Catálogo de Combinatorias Contables OPEX (provee la grilla y el botón disparador del modal).
- **Sucesoras:**
  - `HU-MAS-061`: Bandeja de Mantenimiento de Líneas Presupuestarias OPEX y Enlace a Subproyectos.

---

## 10. Glosario Funcional Específico

- **Centro de Costos (CECO):** Código asignado a la unidad organizativa de Telefónica que asume el costo operativo del servicio.
- **Cuenta Contable:** Identificador del clasificador presupuestario de gasto en el plan general contable corporativo.
- **Área Funcional:** Segmento analítico en SAP para clasificar el destino operativo del recurso financiero.
- **Terna Contable:** Clave compuesta por tres atributos (`CECO` + `Cuenta` + `Área Funcional`) que define unívocamente una imputación de gasto corriente en Más Despliegue.
- **Validación de Unicidad:** Regla lógica que impide que dos registros posean simultáneamente idéntico CECO, Cuenta y Área Funcional en el catálogo.

