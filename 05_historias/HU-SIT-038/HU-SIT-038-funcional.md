---
id: HU-SIT-038
title: "Especificación Funcional: Creación Individual de Modelos de Antenas con Frecuencias Técnicas"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-038 -- Especificación Funcional: Creación Individual de Modelos de Antenas con Frecuencias Técnicas

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-038
* **Título:** Creación Individual de Modelos de Antenas con Frecuencias Técnicas
* **Épica:** Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-037 (Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas)
* **Prioridad:** Alta
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, incorporando acuerdos de auditoría: permiso oficial de creación, cierre directo sin modal de confirmación, validación on-submit de unicidad y soporte de valor 0 en ganancias. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
Para la ingeniería de radiofrecuencia (RF) y la expansión de la red celular (2G, 3G, 4G, 5G), cada antena instalada en torres o estructuras portantes debe encontrarse rigurosamente homologada con sus características físicas y parámetros de radiación por banda de frecuencia.

En la operativa previa, la falta de un flujo estandarizado e interactivo para dar de alta nuevos modelos de antena provocaba:
* **Asignación de Equipamiento no Homologado:** Riesgo de ingresar en las celdas nombres comerciales no estandarizados o con especificaciones técnicas incompletas.
* **Errores en Cálculos Radioeléctricos:** Inconsistencias en las cotas de frecuencia o ganancias que distorsionaban el cálculo automático de la ganancia máxima de antena y la apertura de haz, impactando negativamente los reportes obligatorios de cobertura ante el Ministerio de Transportes y Comunicaciones (MTC).
* **Fricción Operativa:** Necesidad de recurrir a scripts de base de datos o cargas masivas complejas para dar de alta modelos individuales urgentes en despliegues de obra.

### 2.2 Solución Propuesta
Digitalizar e incorporar el formulario modal interactivo de **Creación Individual de Modelos de Antenas con Frecuencias Técnicas**:
1. **Acceso Rápido desde Bandeja:** Disposición del botón primario destacado `CREAR MODELO ANTENA` en la cabecera del módulo `HU-SIT-037`.
2. **Formulario Modal Centralizado:** Despliegue de una ventana emergente (`CREAR MODELO DE ANTENA`) con fondo bloqueante que organiza la captura en dos secciones:
   - **Datos Generales:** Nombre del modelo (hasta 100 caracteres), selector de Proveedor homologado (25 fabricantes) y selector de Tipo de antena (6 tipologías) (`RN-SIT-191`).
   - **Sección Frecuencias Dinámica:** Grilla interactiva que permite registrar una o múltiples filas de sub-bandas con botón `AGREGAR` y botón de papelera por fila (`RN-SIT-192`).
3. **Parámetros RF Completos:** Captura obligatoria de 6 variables por fila: Frecuencia Inferior y Superior en MHz, Anchos de Haz Vertical y Horizontal en grados sexagesimales, y Ganancias Mínima y Máxima en dBi, permitiendo ingresar `0` para representar ganancia no especificada (`RN-SIT-193`).
4. **Validación Preventiva en Pantalla:** Detección inmediata de campos obligatorios vacíos y coherencia física (frecuencia superior > frecuencia inferior y ganancia máxima >= ganancia mínima), resaltando los controles con mensajes en rojo antes de enviar al servidor (`RN-SIT-194`).
5. **Verificación de Unicidad On-Submit:** Evaluación de no duplicidad del nombre al pulsar `GUARDAR`, respondiendo con alerta informativa si el modelo ya existe en el catálogo (`RN-SIT-195`).
6. **Persistencia Atómica y Refresco:** Registro íntegro del modelo y sus frecuencias hijas en una única operación segura, emitiendo notificación de éxito (`MSG-SIT-SUC-014`), cerrando el modal e insertando el registro nuevo en la primera posición de la grilla principal (`RN-SIT-196`).
7. **Cierre Rápido sin Confirmación:** Cierre directo del modal mediante botón `X` o clic fuera del diálogo sin alertas redundantes, descartando los cambios no guardados.

### 2.3 Valor de Negocio y Beneficios
* **Calidad y Homologación de Datos:** Garantía de que solo modelos con parámetros RF validados y consistentes ingresen al inventario nacional.
* **Agilidad en la Operación:** Alta inmediata de nuevos modelos en minutos sin intervención del equipo de sistemas o soporte técnico.
* **Seguridad y Trazabilidad:** Restricción de acceso mediante el permiso oficial `Crear Modelo Antenas` y registro de fecha de creación.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en la Creación de Modelos |
| :--- | :--- | :--- |
| **Ingeniero RF / Planificador de Red** | Personal Interno / Autorizado | Registra nuevos modelos de antena certificados para habilitar su uso en celdas móviles. |
| **Administrador de Sites Inventory** | Personal Interno | Gestiona el catálogo maestro y valida la consistencia de los fabricantes y tipos. |
| **Contratista / Empresa Colaboradora (EECC)** | Personal Externo Autorizado | Registra modelos de antena exclusivamente si su perfil asignado cuenta con el permiso oficial. |
| **Usuario Operativo (Solo Consulta)** | Personal Interno / Externo | Puede visualizar el catálogo pero no dispone del botón de creación ni autorización de registro. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Visualiza Botón "CREAR MODELO ANTENA"? | ¿Autorizado a Guardar? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador** | `Crear Modelo Antenas` | **Sí** | **Sí** | Acceso total al formulario modal y guardado de modelos. |
| **Ingeniero RF (con permiso)** | `Crear Modelo Antenas` | **Sí** | **Sí** | Acceso total al formulario modal y guardado de modelos. |
| **Contratista EECC (con permiso)** | `Crear Modelo Antenas` | **Sí** | **Sí** | Acceso habilitado por matriz RBAC para dar de alta modelos homologados. |
| **Usuario Operativo (sin permiso)** | Ninguno de creación | **No** | **No** | Botón oculto en cabecera; intento directo por API responde `HTTP 403` (`MSG-SIT-ERR-139`). |
| **Contratista EECC (sin permiso)** | Ninguno de creación | **No** | **No** | Bloqueo absoluto de acceso por control de perfiles. |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Barra de Acceso Superior (Cabecera)

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Botón "CREAR MODELO ANTENA"** | Botón Primario Destacado (Fucsia/Magenta) | Esquina superior derecha de la bandeja | Visible únicamente para perfiles con permiso `Crear Modelo Antenas`. Al hacer clic, abre la ventana modal interactiva con fondo bloqueante (`RN-SIT-190`). |

### 4.2 Modal Interactivo "CREAR MODELO DE ANTENA"

| Control / Elemento | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional en Pantalla |
| :--- | :--- | :---: | :--- |
| **Encabezado Modal** | Título de nivel 2 | No | Muestra el texto estático `CREAR MODELO DE ANTENA` en negrita. |
| **Botón Cerrar (`X`)** | Botón con icono en cabecera | No | Cancela la operación y cierra el modal inmediatamente sin solicitar confirmación ni guardar cambios. |
| **Campo "Nombre"** | Input de texto alfanumérico | **Sí** | Permite ingresar el nombre del modelo (hasta 100 caracteres, ej: `Antena xyz`). Si se intenta guardar vacío, resalta con borde rojo y el mensaje `"El nombre es requerido"` (`MSG-SIT-ERR-130`). Unicidad validada al presionar GUARDAR (`RN-SIT-195`). |
| **Selector "Proveedor"** | Selector Desplegable con placeholder | **Sí** | Despliega los 25 fabricantes homologados (Huawei, ESB, Comba, etc.). Si queda sin selección al guardar, resalta en rojo con `"El proveedor es requerido"` (`MSG-SIT-ERR-131`). |
| **Selector "Tipo"** | Selector Desplegable con placeholder | **Sí** | Despliega las 6 tipologías técnicas (Sectorial X/Y/Z, Multibeam, etc.). Si queda sin selección al guardar, resalta en rojo con `"El tipo es requerido"` (`MSG-SIT-ERR-132`). |

### 4.3 Sección Dinámica "Frecuencias"

| Control / Columna | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional en Pantalla |
| :--- | :--- | :---: | :--- |
| **Título "Frecuencias"** | Subtítulo de sección | No | Identifica el bloque de sub-bandas radioeléctricas del modelo. |
| **Botón "AGREGAR"** | Botón Secundario | No | Inserta reactivamente una nueva fila vacía al final del arreglo de frecuencias conservando los datos de las filas anteriores (`RN-SIT-192`). |
| **Frecuencia Inferior** | Input numérico decimal | **Sí** | Cota mínima de operación en MHz (ej: `12`, `690.00`). Si está vacío o no es numérico, muestra `"Ingrese un valor numérico válido"` (`MSG-SIT-ERR-133`). Debe ser estrictamente menor a Frecuencia Superior (`RN-SIT-194`). |
| **Frecuencia Superior** | Input numérico decimal | **Sí** | Cota máxima de operación en MHz (ej: `15`, `803.00`). Obligatorio. Si es menor o igual a Frecuencia Inferior, muestra error `"La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior."` (`MSG-SIT-ERR-135`). |
| **Ancho Haz Vertical** | Input numérico decimal | **Sí** | Apertura vertical del lóbulo en grados (ej: `24`, `8.80`). Rango permitido: > 0 y ≤ 360°. Error si vacío o inválido (`MSG-SIT-ERR-133`). |
| **Ancho Haz Horizontal** | Input numérico decimal | **Sí** | Apertura horizontal del lóbulo en grados (ej: `24`, `68.00`). Rango permitido: > 0 y ≤ 360°. Error si vacío o inválido (`MSG-SIT-ERR-133`). |
| **Ganancia Mínima dBi** | Input numérico decimal | **Sí** | Ganancia directiva mínima en dBi (ej: `0`, `15.50`). Admite valor 0 o positivo para indicar ganancia no especificada o nula (`RN-SIT-193`). |
| **Ganancia Máxima dBi** | Input numérico decimal | **Sí** | Ganancia directiva máxima en dBi (ej: `0`, `16.50`). Debe ser mayor o igual a Ganancia Mínima (`RN-SIT-194`). Si es menor, muestra `"La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi."` (`MSG-SIT-ERR-136`). |
| **Botón Papelera (Eliminar)** | Botón de fila con icono de papelera | Condicional | Elimina la fila correspondiente. Si solo existe 1 fila en el modal, este botón permanece deshabilitado para evitar dejar el modelo sin frecuencias (`RN-SIT-192`). |

### 4.4 Barra de Acciones del Pie del Modal

| Componente | Tipo de Control | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Botón "GUARDAR"** | Botón Primario (Submit) | Dispara la validación preventiva de todos los campos en pantalla. Si no hay errores, envía los datos al servidor, muestra estado de carga, emite notificación de éxito (`MSG-SIT-SUC-014`), cierra el modal y recarga la grilla principal mostrando el nuevo modelo en primera posición. |

---

## 5. Reglas de Negocio y Lógica de Operación

### `RN-SIT-190`: Control de Acceso y Autorización RBAC para Creación de Modelos
* **Privilegio Exigido:** La creación de modelos exige que el rol del usuario contenga el permiso oficial `Crear Modelo Antenas`.
* **Visibilidad del Botón:** Si el usuario no tiene este permiso, el botón `CREAR MODELO ANTENA` no se muestra en la interfaz. Cualquier intento de consumo directo por API responde `HTTP 403 Forbidden` (`MSG-SIT-ERR-139`).
* **Alcance Universal:** Aplica para personal interno y para contratistas/empresas colaboradoras (EECC) autorizadas.

### `RN-SIT-191`: Obligatoriedad y Restricciones de Atributos Generales
* **Campos Mandatorios:** `Nombre`, `Proveedor` y `Tipo` no admiten valores nulos ni selecciones vacías.
* **Denominación del Modelo:** Cadena alfanumérica de hasta 100 caracteres. Al pulsar guardar, si está vacío resalta en rojo con `MSG-SIT-ERR-130`: *"El nombre es requerido"*.
* **Listas Desplegables Oficiales:** `Proveedor` se selecciona entre los 25 fabricantes homologados y `Tipo` entre las 6 tipologías oficiales. Si no se selecciona opción, resaltan en rojo con `MSG-SIT-ERR-131` y `MSG-SIT-ERR-132`.

### `RN-SIT-192`: Cardinalidad Mínima y Dinamismo de Filas de Frecuencia
* **Fila Mínima Obligatoria:** Un modelo de antena no puede guardarse con cero frecuencias; debe poseer al menos una fila completa (`frecuencias.length >= 1`).
* **Protección Poka-Yoke de Fila Única:** Al abrir el formulario se presenta una primera fila editable. Cuando solo existe 1 fila en pantalla, el botón de eliminación (papelera) permanece deshabilitado para impedir borrar la fila obligatoria.
* **Adición Dinámica:** El botón `AGREGAR` inserta una nueva fila vacía al final del formulario sin alterar los datos ya capturados en las filas previas.

### `RN-SIT-193`: Formato y Precisión de Parámetros de Radiofrecuencia
* **Valores Numéricos:** Los 6 parámetros por fila son numéricos positivos y aceptan hasta 5 decimales.
* **Soporte de Valor 0 en Ganancia:** Se permite explícitamente el valor `0` en `Ganancia Mínima dBi` y `Ganancia Máxima dBi` para representar ganancias no especificadas o nulas.
* **Alerta por Campo Vacío o Letras:** Si se ingresa texto no numérico o se deja en blanco algún parámetro, el control resalta en rojo con `MSG-SIT-ERR-133`: *"Ingrese un valor numérico válido"*.

### `RN-SIT-194`: Consistencia Lógica y Validación Preventiva de Rangos RF
* **Coherencia Física de Frecuencia:** `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior`. Si es menor o igual, se bloquea el guardado con `MSG-SIT-ERR-135`.
* **Coherencia de Ganancias:** `Ganancia Máxima dBi` debe ser mayor o igual que `Ganancia Mínima dBi`. Si es menor, se bloquea el guardado con `MSG-SIT-ERR-136`.
* **Validación Preventiva Bloqueante:** Toda validación de formato, obligatoriedad y coherencia física se ejecuta de forma síncrona en cliente al pulsar `GUARDAR`, impidiendo el envío al servidor mientras existan errores visuales.

### `RN-SIT-195`: Unicidad de Denominación de Modelo (On-Submit)
* **Unicidad en Catálogo:** El nombre del modelo debe ser único en todo el inventario nacional, evaluado de forma insensible a mayúsculas/minúsculas y aplicando limpieza de espacios marginales (`trim()`).
* **Momento de Validación:** Se evalúa exclusivamente al hacer clic sobre el botón `GUARDAR`. Si el nombre ya está registrado, el sistema bloquea el guardado con `MSG-SIT-ERR-137` y conserva los datos en el modal para corrección del usuario.

### `RN-SIT-196`: Atomicidad Transaccional, Notificación y Refresco
* **Transacción Atómica:** La cabecera del modelo y sus frecuencias hijas se persisten en una única operación indivisible. Si ocurre un fallo en cualquier registro, se anula la operación completa.
* **Feedback y Refresco:** Al confirmarse la persistencia exitosa, el sistema emite el Toast superior `MSG-SIT-SUC-014` (*"Modelo de antena guardado con éxito"*), cierra el modal automáticamente y refresca la grilla principal mostrando el nuevo modelo en la primera posición.

### `RN-SIT-005`: Segregación de Datos y Multitenancy Compartido
* El catálogo maestro es compartido a nivel nacional entre Telefónica e Integratel; la facultad de creación se rige por el permiso RBAC `Crear Modelo Antenas`.

---

## 6. Diagrama de Flujo del Proceso Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Apertura e Ingreso en Modal 'CREAR MODELO DE ANTENA'"]
        A(["🟢 Inicio: Usuario en vista Modelo Antenas"]) --> B{"¿Posee permiso 'Crear Modelo Antenas'?"}
        B -- "No" --> C["Botón CREAR MODELO ANTENA no visible en cabecera"]
        C --> D(["🔴 Fin: Sin Permiso"])
        B -- "Sí" --> E["Usuario hace clic en botón 'CREAR MODELO ANTENA'"]
        E --> F["Desplegar modal con fondo bloqueante y primera fila de frecuencias vacía"]
        F --> G["Usuario ingresa Nombre, selecciona Proveedor y Tipo de Antena"]
        G --> H["Completar parámetros de frecuencia en la fila"]
        H --> I{"¿Requiere agregar más frecuencias?"}
        I -- "Sí" --> J["Hacer clic en botón 'AGREGAR'"]
        J --> K["Añadir nueva fila vacía al final del arreglo"]
        K --> H
        I -- "No" --> L{"¿Desea cancelar la operación?"}
        L -- "Sí" --> M["Hacer clic en 'X' o fuera del modal"]
        M --> N["Cerrar modal directamente sin confirmación ni persistir datos"]
        N --> O(["🔴 Fin: Operación Cancelada"])
        L -- "No" --> P["Usuario hace clic sobre el botón 'GUARDAR'"]
    end

    subgraph S2 ["2. Validación Preventiva en Pantalla y Persistencia"]
        P --> Q{"¿Campos generales completos y válidos?"}
        Q -- "No" --> R["Resaltar campos en rojo con mensajes MSG-SIT-ERR-130..132"]
        R --> G
        Q -- "Sí" --> S{"¿Parámetros de frecuencias numéricos y válidos?"}
        S -- "No" --> T["Resaltar inputs en rojo con mensaje MSG-SIT-ERR-133"]
        T --> H
        S -- "Sí" --> U{"¿Frecuencia Superior > Frecuencia Inferior?"}
        U -- "No" --> V["Mostrar mensaje de error MSG-SIT-ERR-135"]
        V --> H
        U -- "Sí" --> W{"¿Ganancia Máxima >= Ganancia Mínima?"}
        W -- "No" --> X["Mostrar mensaje de error MSG-SIT-ERR-136"]
        X --> H
        W -- "Sí" --> Y["Enviar petición de creación al servidor"]
        Y --> Z{"¿El nombre del modelo ya existe?"}
        Z -- "Sí" --> AA["Mostrar error de duplicidad MSG-SIT-ERR-137"]
        AA --> G
        Z -- "No" --> AB["Persistir atómicamente el modelo y sus frecuencias hijas"]
        AB --> AC["Desplegar Toast de éxito MSG-SIT-SUC-014"]
        AC --> AD["Cerrar modal automáticamente"]
        AD --> AE["Refrescar grilla mostrando el nuevo modelo en primera fila"]
        AE --> AF(["🔴 Fin: Modelo Guardado con Éxito"])
    end
```

---

## 7. Catálogo de Mensajes del Sistema

### 7.1 Mensaje de Notificación de Éxito
* **`MSG-SIT-SUC-014`**: *"Modelo de antena guardado con éxito."*  
  - **Tipo:** Toast flotante superior verde.  
  - **Detonante:** Tras persistir atómicamente en base de datos la cabecera del modelo y sus frecuencias técnicas asociadas (`RN-SIT-196`).

### 7.2 Mensajes de Validación en Línea (Formulario Modal)
* **`MSG-SIT-ERR-130`**: *"El nombre es requerido"*  
  - **Tipo:** Texto de validación en color rojo bajo el campo `Nombre`.  
  - **Detonante:** Al intentar guardar el formulario con el campo de texto vacío (`RN-SIT-191`).
* **`MSG-SIT-ERR-131`**: *"El proveedor es requerido"*  
  - **Tipo:** Texto de validación en color rojo bajo el selector `Proveedor`.  
  - **Detonante:** Al intentar guardar sin haber seleccionado un fabricante homologado (`RN-SIT-191`).
* **`MSG-SIT-ERR-132`**: *"El tipo es requerido"*  
  - **Tipo:** Texto de validación en color rojo bajo el selector `Tipo`.  
  - **Detonante:** Al intentar guardar sin haber seleccionado una tipología técnica (`RN-SIT-191`).
* **`MSG-SIT-ERR-133`**: *"Ingrese un valor numérico válido"*  
  - **Tipo:** Texto de validación en color rojo bajo cualquiera de los 6 inputs numéricos de frecuencia.  
  - **Detonante:** Cuando un campo de frecuencia queda vacío o contiene caracteres alfanuméricos/no válidos (`RN-SIT-193`).

### 7.3 Mensajes de Error y Bloqueo
* **`MSG-SIT-ERR-134`**: *"Debe registrar al menos un rango de frecuencias para el modelo de antena."*  
  - **Tipo:** Banner de alerta en el modal.  
  - **Detonante:** Validación de cardinalidad mínima en caso de arreglo de frecuencias vacío (`RN-SIT-192`).
* **`MSG-SIT-ERR-135`**: *"La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior."*  
  - **Tipo:** Alerta en línea o notificación en la fila de frecuencia afectada.  
  - **Detonante:** Cuando la cota superior en MHz es menor o igual a la inferior en la misma fila (`RN-SIT-194`).
* **`MSG-SIT-ERR-136`**: *"La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi."*  
  - **Tipo:** Alerta en línea o notificación en la fila de frecuencia afectada.  
  - **Detonante:** Cuando la ganancia directiva máxima es numéricamente menor a la mínima configurada (`RN-SIT-194`).
* **`MSG-SIT-ERR-137`**: *"Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}."*  
  - **Tipo:** Notificación Toast roja o banner de error en cabecera del modal.  
  - **Detonante:** Respuesta del servidor ante colisión de unicidad (case-insensitive) del nombre (`RN-SIT-195`).
* **`MSG-SIT-ERR-138`**: *"Error al registrar el modelo de antena. Verifique los datos o intente nuevamente."*  
  - **Tipo:** Notificación de error transaccional.  
  - **Detonante:** Falla de persistencia en base de datos o indisponibilidad de servicio (`RN-SIT-196`).
* **`MSG-SIT-ERR-139`**: *"No cuenta con los permisos necesarios para crear modelos de antenas."*  
  - **Tipo:** Notificación de acceso denegado.  
  - **Detonante:** Intento no autorizado de invocar el guardado de modelos sin el permiso oficial (`RN-SIT-190`).

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-SIT-038 @smoke @creation @happy_path
Scenario: Registro exitoso de un nuevo modelo de antena con dos frecuencias técnicas
  Given que el usuario cuenta con el permiso oficial "Crear Modelo Antenas"
  And se encuentra en la pantalla de Modelos de Antenas
  When hace clic sobre el botón "CREAR MODELO ANTENA"
  Then se despliega la ventana modal "CREAR MODELO DE ANTENA" con fondo bloqueante
  When el usuario ingresa en el campo Nombre "Antena xyz"
  And selecciona en Proveedor "HUAWEI"
  And selecciona en Tipo "SECTORIAL X/Y/Z"
  And completa en la primera fila de frecuencia: Inferior "12", Superior "15", Haz Vert "24", Haz Horiz "24", Gan Min "0", Gan Max "0"
  And hace clic en el botón "AGREGAR"
  And completa en la segunda fila: Inferior "15.6", Superior "16", Haz Vert "22", Haz Horiz "22", Gan Min "24", Gan Max "24"
  And presiona el botón "GUARDAR"
  Then el sistema persiste de forma atómica el modelo de antena y sus dos frecuencias
  And despliega la notificación de éxito "Modelo de antena guardado con éxito" (MSG-SIT-SUC-014)
  And el modal se cierra automáticamente
  And la grilla principal se refresca mostrando "Antena xyz" en la primera fila

@HU-SIT-038 @validation @frontend_blocking @negative
Scenario: Bloqueo preventivo en formulario modal al intentar guardar con campos obligatorios vacíos
  Given que el usuario tiene abierto el modal "CREAR MODELO DE ANTENA"
  When deja todos los campos en blanco y presiona el botón "GUARDAR"
  Then el sistema detiene el submit sin enviar datos al servidor
  And resalta el campo Nombre con el mensaje "El nombre es requerido" (MSG-SIT-ERR-130)
  And resalta el selector Proveedor con "El proveedor es requerido" (MSG-SIT-ERR-131)
  And resalta el selector Tipo con "El tipo es requerido" (MSG-SIT-ERR-132)
  And resalta los 6 campos de frecuencia con "Ingrese un valor numérico válido" (MSG-SIT-ERR-133)

@HU-SIT-038 @validation @rf_logic @negative
Scenario: Validación de coherencia física en rangos de frecuencia y ganancias
  Given que el usuario diligencia los datos generales del modelo
  When en la fila de frecuencia ingresa Frecuencia Inferior "1800" y Frecuencia Superior "1700"
  And presiona el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior." (MSG-SIT-ERR-135)
  When corrige la frecuencia e ingresa Ganancia Mínima "20" y Ganancia Máxima "15"
  And presiona el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi." (MSG-SIT-ERR-136)

@HU-SIT-038 @validation @uniqueness @negative
Scenario: Intento de registro con nombre de modelo preexistente
  Given que ya existe en el catálogo un modelo con nombre "AAU5356"
  When el usuario intenta registrar un nuevo modelo ingresando "aau5356"
  And presiona el botón "GUARDAR"
  Then el sistema detecta la colisión de unicidad insensible a mayúsculas
  And presenta el mensaje de error "Ya existe un modelo de antena registrado con el nombre especificado: aau5356." (MSG-SIT-ERR-137)
  And el modal permanece abierto conservando la información diligenciada

@HU-SIT-038 @ui @cancellation
Scenario: Cancelación directa del modal sin confirmación
  Given que el usuario tiene abierto el modal y ha capturado datos parciales
  When hace clic en el botón de cierre "X" o fuera del modal
  Then el modal se cierra inmediatamente sin mostrar advertencias ni diálogos de confirmación
  And los datos diligenciados se descartan sin alterar el inventario

@HU-SIT-038 @security @rbac @negative
Scenario: Bloqueo de funcionalidad para usuario sin privilegios
  Given que un usuario no tiene configurado el permiso "Crear Modelo Antenas" en su perfil
  Then el botón "CREAR MODELO ANTENA" no se encuentra visible en la cabecera
  When intenta forzar la acción de guardado
  Then el sistema deniega la operación con el mensaje "No cuenta con los permisos necesarios para crear modelos de antenas." (MSG-SIT-ERR-139)
```

---

## 9. Matriz de Trazabilidad de Requerimientos

| Requerimiento Funcional | Componente UI / Proceso | Reglas de Negocio Asociadas | Mensajes Involucrados | Criterio de Aceptación BDD |
| :--- | :--- | :--- | :--- | :--- |
| **Acceso a Creación** | Botón CREAR MODELO ANTENA | `RN-SIT-190`, `RN-SIT-185` | `MSG-SIT-ERR-139` | `Scenario: Registro exitoso de un nuevo modelo...`, `Scenario: Bloqueo de funcionalidad para usuario...` |
| **Obligatoriedad de Cabecera** | Inputs Nombre, Proveedor, Tipo | `RN-SIT-191` | `MSG-SIT-ERR-130..132` | `Scenario: Bloqueo preventivo en formulario modal...` |
| **Cardinalidad de Frecuencias** | Grilla Frecuencias y Botón AGREGAR | `RN-SIT-192`, `RN-SIT-193` | `MSG-SIT-ERR-133..134` | `Scenario: Registro exitoso de un nuevo modelo...` |
| **Consistencia de Rangos RF** | Inputs Frecuencias y Ganancias | `RN-SIT-194` | `MSG-SIT-ERR-135..136` | `Scenario: Validación de coherencia física en rangos...` |
| **Unicidad de Nombre (On-Submit)**| Input Nombre y Botón GUARDAR | `RN-SIT-195` | `MSG-SIT-ERR-137` | `Scenario: Intento de registro con nombre de modelo preexistente` |
| **Persistencia Atómica y Refresco**| Transacción Backend y Grilla | `RN-SIT-196` | `MSG-SIT-SUC-014`, `MSG-SIT-ERR-138` | `Scenario: Registro exitoso de un nuevo modelo...` |
| **Cancelación Directa sin Diálogo**| Botón 'X' y Backdrop | Definición funcional | N/A (Descarte directo) | `Scenario: Cancelación directa del modal sin confirmación` |

---

## 10. Evidencias Visuales y Referencias de Pantalla

### Referencia Visual 01: Pantalla Principal de Modelos de Antenas
* **Ubicación:** `assets/vista_modelo_antenas_1.png`
* **Descripción:** Bandeja principal de modelos de antenas con el botón destacado `CREAR MODELO ANTENA` en estilo fucsia corporativo en la esquina superior derecha.

### Referencia Visual 02: Modal Inicial de Creación (Estado Vacío)
* **Ubicación:** `assets/modal_crear_modelo_antena.png`
* **Descripción:** Ventana emergente superpuesta con fondo bloqueante titulada `CREAR MODELO DE ANTENA`, mostrando los campos Nombre, Proveedor y Tipo en blanco, el botón AGREGAR, la primera fila de frecuencia vacía con botón papelera deshabilitado y el botón GUARDAR.

### Referencia Visual 03: Modal con Datos Diligenciados y Múltiples Frecuencias
* **Ubicación:** `assets/modal_crear_modelo_antena_con_datos.png`
* **Descripción:** Formulario completamente diligenciado con Nombre = `Antena xyz`, Proveedor = `HUAWEI`, Tipo = `SECTORIAL X/Y/Z` y dos filas de frecuencia configuradas activas.

### Referencia Visual 04: Demostración de Validación de Campos Obligatorios
* **Ubicación:** `assets/modal_crear_modelo_antena_validacion_campos_obligatorios.png`
* **Descripción:** Comportamiento reactivo de error al pulsar GUARDAR con campos vacíos, mostrando bordes rojos de error y mensajes descriptivos en línea bajo cada control mandatorio.

