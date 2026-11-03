---
id: HU-SIT-039
title: "Especificación Funcional: Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas"
domain: sites_inventory
bounded_context: gestion_celdas
status: Generated
last_updated: 2026-11-03
---

# HU-SIT-039 -- Especificación Funcional: Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas

---

## 1. Identificación y Control de Cambios

### 1.1 Metadatos de la Historia de Usuario
* **Código de la Historia:** HU-SIT-039
* **Título:** Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas
* **Épica:** Gestión de Catálogo de Modelos de Antenas y Frecuencias Técnicas (HL-SIT-002)
* **Dominio / Bounded Context:** `sites_inventory` / `gestion_celdas`
* **Dependencias Compartidas:** `usuarios` (Autenticación, Roles y Permisos RBAC)
* **Historias Prerrequisito:** HU-SIT-001 (Consulta y Listado de Códigos Únicos), HU-SIT-037 (Consulta y Visualización de Modelos de Antenas y Frecuencias Asociadas), HU-SIT-038 (Creación Individual de Modelos de Antenas con Frecuencias Técnicas)
* **Prioridad:** Alta
* **Estado:** Generated (Generado - Pendiente de Validación Funcional)
* **Fecha de Emisión:** 2026-11-03

### 1.2 Control de Versiones

| Versión | Fecha | Autor | Descripción del Cambio |
| :---: | :---: | :--- | :--- |
| **1.0.0** | 2026-11-03 | Antigravity AI / Analista Funcional | Generación limpia inicial de la especificación funcional a partir del borrador auditado, incorporando acuerdos de auditoría: control RBAC oficial con permiso `Editar Modelo Antenas`, cierre directo del drawer sin confirmación interactiva, validación on-submit de unicidad, soporte de valor 0 en ganancias y validación en caliente al eliminar frecuencias con celdas asociadas. |

---

## 2. Resumen Ejecutivo y Objetivos de Negocio

### 2.1 Problema de Negocio
En la infraestructura de telecomunicaciones móviles, los modelos de antenas representan la entidad técnica central que determina los patrones de radiación, ganancias directivas y aperturas de haz para todas las celdas y sectores desplegados en campo (tecnologías 2G, 3G, 4G y 5G).

Durante el ciclo de vida del inventario, surgen necesidades continuas de:
* **Corrección de Especificaciones:** Rectificar nombres técnicos, actualizar proveedores asignados o afinar rangos de frecuencia tras homologaciones de fábrica.
* **Ampliación Multibanda:** Incorporar nuevas sub-bandas radioeléctricas a modelos existentes sin darlos de baja ni generar registros duplicados innecesarios.
* **Depuración de Bandas Obsoletas:** Eliminar rangos de frecuencia no utilizados, garantizando que ninguna celda activa quede huérfana o con inconsistencias de cálculo de cobertura.

En el sistema legacy, la carencia de validaciones reactivas unificadas y la falta de verificación en caliente sobre celdas operativas activas conllevaban riesgos de inconsistencia en el catálogo maestro y potenciales errores en el cálculo de potencia isotrópica radiada equivalente (PIRE) reportada ante los entes reguladores.

### 2.2 Solución Propuesta
Digitalizar y estandarizar el proceso de **Edición Individual de Modelos de Antenas y Gestión de Frecuencias Asociadas** mediante una experiencia interactiva en panel lateral (drawer):
1. **Acceso Contextual en Grilla:** Disposición de la opción `Editar modelo antena` dentro del menú contextual de fila (`⋮`) en la bandeja principal de `HU-SIT-037`.
2. **Panel Lateral Drawer:** Despliegue de un panel lateral titulado `EDITAR MODELO DE ANTENA` con precarga completa de los atributos vigentes de cabecera y de la totalidad de frecuencias técnicas asociadas.
3. **Gestión Flexible de Atributos Generales:** Edición del nombre comercial/técnico (hasta 100 caracteres), selección entre los 25 fabricantes homologados y tipologías de radiación autorizadas (`RN-SIT-199`).
4. **Matriz Dinámica de Frecuencias:** Capacidad de modificar valores numéricos existentes, incorporar nuevas bandas con el botón `AGREGAR` y eliminar sub-bandas innecesarias mediante el botón papelera (`RN-SIT-200`).
5. **Protección de Integridad con Celdas:** Verificación en caliente al presionar el ícono de papelera; si la frecuencia está en uso por celdas activas, el sistema bloquea su eliminación alertando al usuario y requiriendo la reasignación previa de dichas celdas (`RN-SIT-204`).
6. **Validación Preventiva y On-Submit:** Verificación síncrona en cliente y backend al pulsar `GUARDAR` para cotas de frecuencia, límites de ganancia (admitiendo valor 0) y unicidad de nombre con exclusión del propio ID (`RN-SIT-201`, `RN-SIT-202`, `RN-SIT-203`).
7. **Persistencia Atómica y Refresco:** Actualización atómica de cabecera y frecuencias en una sola operación transaccional, con notificación de éxito (`MSG-SIT-SUC-015`), cierre automático del drawer y actualización inmediata de la grilla (`RN-SIT-205`).
8. **Cierre Rápido Directo:** Cierre del panel mediante botón `✕` o clic fuera del área sin diálogos obstructivos, descartando cambios no persistidos.

### 2.3 Valor de Negocio y Beneficios
* **Continuidad Operativa:** Permite corregir y expandir especificaciones de equipos sin duplicar registros en el catálogo nacional.
* **Seguridad de Red:** Impide la eliminación accidental de bandas de frecuencia vinculadas a celdas operativas en servicio.
* **Trazabilidad y Calidad de Datos:** Refleja en tiempo real las modificaciones sobre los algoritmos de cálculo de cobertura y radiación.

---

## 3. Actores y Matriz de Permisos (RBAC)

### 3.1 Actores del Proceso

| Actor / Rol | Tipo de Usuario | Responsabilidad Operativa en la Edición de Modelos |
| :--- | :--- | :--- |
| **Ingeniero RF / Planificador de Red** | Personal Interno Autorizado | Actualiza especificaciones técnicas, ganancias y anchos de haz de antenas homologadas. |
| **Administrador de Sites Inventory** | Personal Interno | Administra el catálogo maestro y gestiona correcciones de fabricantes y tipologías. |
| **Contratista / Empresa Colaboradora (EECC)** | Personal Externo Autorizado | Ejecuta modificaciones técnicas exclusivamente si su perfil cuenta con el permiso oficial asignado. |
| **Usuario Operativo (Solo Lectura)** | Personal Interno / Externo | Puede consultar el listado y ver frecuencias en modal de lectura, pero no tiene acceso a edición. |

### 3.2 Matriz de Autorización RBAC

| Rol / Perfil | Permiso Requerido | ¿Visualiza Opción "Editar modelo antena"? | ¿Autorizado a Guardar Cambios? | Comportamiento del Sistema |
| :--- | :--- | :---: | :---: | :--- |
| **Administrador** | `Editar Modelo Antenas` | **Sí** | **Sí** | Acceso completo al drawer de edición y persistencia de cambios. |
| **Ingeniero RF (con permiso)** | `Editar Modelo Antenas` | **Sí** | **Sí** | Acceso completo al drawer de edición y persistencia de cambios. |
| **Contratista EECC (con permiso)** | `Editar Modelo Antenas` | **Sí** | **Sí** | Acceso habilitado conforme a la matriz de roles y permisos corporativos. |
| **Usuario Consulta (sin permiso)** | Ninguno de edición | **No** | **No** | Opción oculta en el menú `⋮`; llamada directa por API retorna `HTTP 403` (`MSG-SIT-ERR-140`). |
| **Contratista EECC (sin permiso)** | Ninguno de edición | **No** | **No** | Denegación absoluta de acceso por políticas RBAC. |

---

## 4. Interfaz de Usuario y Matriz de Componentes

### 4.1 Menú Contextual de Fila (Grilla Maestra)

| Control en Pantalla | Tipo de Componente | Ubicación | Comportamiento Funcional |
| :--- | :--- | :--- | :--- |
| **Menú de Acción (`⋮`)** | Botón flotante por fila | Columna Acción de la grilla | Despliega el menú contextual con las opciones disponibles (`HU-SIT-037`). |
| **Opción "Editar modelo antena"** | Ítem de menú con ícono lápiz | Dentro del menú flotante | Visible para usuarios con permiso `Editar Modelo Antenas`. Abre el panel drawer lateral precargando los datos del registro (`RN-SIT-197`, `RN-SIT-198`). |
| **Opción "Ver Frecuencias"** | Ítem de menú con ícono lista | Dentro del menú flotante | Abre la ventana modal de solo lectura de frecuencias técnicas (`HU-SIT-037`). |

### 4.2 Panel Lateral Drawer ("EDITAR MODELO DE ANTENA")

| Control / Elemento | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional y Precarga |
| :--- | :--- | :---: | :--- |
| **Título del Panel** | Encabezado fijo | No | Muestra el texto estático `EDITAR MODELO DE ANTENA`. |
| **Botón Cerrar (`✕`)** | Botón de ícono en esquina superior | No | Cierra el panel inmediatamente descartando cambios sin mostrar mensajes de confirmación. |
| **Campo "Nombre"** | Input de texto alfanumérico | **Sí** | Precarga el nombre actual (ej: `Antena xyz`). Admite hasta 100 caracteres. Si queda vacío al guardar, se bordea en rojo con `MSG-SIT-ERR-130`. Unicidad evaluada al pulsar GUARDAR (`RN-SIT-199`, `RN-SIT-203`). |
| **Selector "Proveedor"** | Selector Desplegable (Select) | **Sí** | Precarga el fabricante actual (ej: `HUAWEI`, `ANDREW`). Permite seleccionar entre las 25 opciones del catálogo homologado. Error si queda sin selección: `MSG-SIT-ERR-131`. |
| **Selector "Tipo"** | Selector Desplegable (Select) | **Sí** | Precarga la tipología técnica actual (ej: `SECTORIAL X/Y/Z`). Permite seleccionar entre las 6 opciones homologadas. Error si queda sin selección: `MSG-SIT-ERR-132`. |

### 4.3 Sección Dinámica "Frecuencias"

| Control / Columna | Tipo de Componente | ¿Obligatorio? | Comportamiento Funcional y Precarga |
| :--- | :--- | :---: | :--- |
| **Título de Sección** | Subtítulo | No | Muestra el título `Frecuencias` y agrupa la matriz técnica. |
| **Botón "AGREGAR"** | Botón Secundario | No | Inserta reactivamente una nueva fila vacía al final del arreglo de frecuencias conservando los valores de las filas existentes (`RN-SIT-200`). |
| **Frecuencia Inferior** | Input numérico decimal | **Sí** | Precarga cota mínima en MHz (ej: `10`, `11.00`). Numérico positivo hasta 5 decimales. Error si vacío o inválido: `MSG-SIT-ERR-133`. Debe ser menor a Superior (`RN-SIT-202`). |
| **Frecuencia Superior** | Input numérico decimal | **Sí** | Precarga cota máxima en MHz (ej: `11`, `13.00`). Numérico positivo hasta 5 decimales. Error si vacío: `MSG-SIT-ERR-133`. Debe ser mayor a Inferior: `MSG-SIT-ERR-135`. |
| **Ancho Haz Vertical** | Input numérico decimal | **Sí** | Precarga apertura vertical en grados sexagesimales (ej: `22`, `24.00`). Rango permitido: > 0 y ≤ 360°. Error si vacío o inválido: `MSG-SIT-ERR-133`. |
| **Ancho Haz Horizontal** | Input numérico decimal | **Sí** | Precarga apertura horizontal en grados sexagesimales (ej: `22`, `24.00`). Rango permitido: > 0 y ≤ 360°. Error si vacío o inválido: `MSG-SIT-ERR-133`. |
| **Ganancia Mínima dBi** | Input numérico decimal | **Sí** | Precarga ganancia directiva mínima (ej: `0`, `21.00`). Admite valor `0` para indicar ganancia no especificada o nula (`RN-SIT-201`). |
| **Ganancia Máxima dBi** | Input numérico decimal | **Sí** | Precarga ganancia directiva máxima (ej: `0`, `22.00`). Debe ser mayor o igual a Ganancia Mínima (`RN-SIT-202`). Error si menor: `MSG-SIT-ERR-136`. |
| **Botón Eliminar (Papelera)** | Botón de fila con ícono papelera | Condicional | Si solo existe 1 fila, permanece deshabilitado (`RN-SIT-200`). Al presionarlo, verifica en caliente si la frecuencia está en uso por celdas activas; si tiene celdas, bloquea con `MSG-SIT-ERR-142`. Si no tiene celdas, remueve la fila (`RN-SIT-204`). |

### 4.4 Barra de Acciones del Pie del Drawer

| Componente | Tipo de Control | Comportamiento Funcional |
| :--- | :--- | :--- |
| **Botón "GUARDAR"** | Botón Primario (Submit con ícono de disquete) | Dispara la validación preventiva de todos los campos. Si es válido, envía la actualización al servidor, muestra estado de carga, emite notificación de éxito (`MSG-SIT-SUC-015`), cierra el panel automáticamente y refresca la fila correspondiente en la grilla principal conservando la página y filtros vigentes. |

---

## 5. Reglas de Negocio y Lógica de Operación

### `RN-SIT-197`: Control de Acceso y Autorización RBAC para Edición de Modelos de Antenas
* **Permiso Obligatorio:** La modificación de atributos de modelos de antenas y sus frecuencias exige que el usuario posea el permiso oficial `Editar Modelo Antenas`.
* **Visibilidad en Interfaz:** Si el usuario no tiene dicho permiso, la opción `Editar modelo antena` no se renderiza en el menú contextual. Si se intenta consumir directamente el servicio de actualización, el sistema bloquea con `HTTP 403 Forbidden` (`MSG-SIT-ERR-140`).
* **Cobertura:** Rige para personal interno y para contratistas externos autorizados.

### `RN-SIT-198`: Precarga de Datos Existentes y Comportamiento del Drawer/Modal de Edición
* **Apertura y Carga:** Al pulsar `Editar modelo antena`, se abre el drawer y se precargan automáticamente los valores vigentes de `Nombre`, `Proveedor`, `Tipo` y todas las filas de frecuencias asociadas.
* **Control de Existencia:** Si el modelo solicitado no existe o fue dado de baja concurrentemente, se presenta el mensaje de error `MSG-SIT-ERR-141`.
* **Cierre Directo:** Si el usuario presiona el botón `✕` o hace clic fuera del drawer, el panel se cierra directamente sin solicitar confirmación preventiva, descartando los cambios no guardados.

### `RN-SIT-199`: Obligatoriedad y Validación de Atributos Generales en Edición
* **Campos Requeridos:** `Nombre`, `Proveedor` y `Tipo` son mandatorios.
* **Validación de Texto:** Si se vacía el campo `Nombre`, se resalta con borde rojo y el mensaje `"El nombre es requerido"` (`MSG-SIT-ERR-130`).
* **Validación de Selectores:** Si se anula la selección de proveedor o tipo, se resaltan con `"El proveedor es requerido"` (`MSG-SIT-ERR-131`) o `"El tipo es requerido"` (`MSG-SIT-ERR-132`).

### `RN-SIT-200`: Cardinalidad Mínima y Reconciliación Dinámica de Frecuencias
* **Mínimo de Frecuencias:** Todo modelo debe conservar al menos una fila de frecuencia técnica (`frecuencias.length >= 1`).
* **Protección Poka-Yoke:** Cuando solo existe una fila en pantalla, el botón de papelera se mantiene deshabilitado para impedir que el usuario elimine la única frecuencia disponible.
* **Adición Dinámica:** El botón `AGREGAR` añade una nueva fila con inputs vacíos al final del arreglo sin alterar las filas preexistentes.

### `RN-SIT-201`: Formato y Precisión Numérica de Parámetros de Radiofrecuencia en Edición
* **Precisión Numérica:** Los 6 parámetros por fila son numéricos positivos con hasta 5 decimales. Separador decimal: punto (`.`).
* **Soporte de Valor 0:** Se autoriza explícitamente el ingreso de `0` en ganancia mínima y máxima para representar ganancias nulas o no especificadas.
* **Control de Caracteres Inválidos:** Si se ingresan letras o símbolos inválidos (ej: `¡`), el control se resalta en rojo con `"Ingrese un valor numérico válido"` (`MSG-SIT-ERR-133`).

### `RN-SIT-202`: Consistencia Lógica y Validación de Límites en Rangos de Radiofrecuencia
* **Regla Física de Frecuencias:** `Frecuencia Superior` debe ser estrictamente mayor que `Frecuencia Inferior`. De lo contrario, se bloquea el guardado con `MSG-SIT-ERR-135`.
* **Regla de Ganancias:** `Ganancia Máxima dBi` debe ser mayor o igual que `Ganancia Mínima dBi`. De lo contrario, se bloquea el guardado con `MSG-SIT-ERR-136`.
* **Evaluación On-Submit:** La validación de consistencia lógica se ejecuta de forma síncrona al pulsar el botón `GUARDAR`.

### `RN-SIT-203`: Unicidad de Denominación de Modelo en Modificación (Exclusión de Registro Propio)
* **Unicidad Excluyente:** El nombre modificado debe ser único en el catálogo maestro nacional, excluyendo el identificador del propio registro en edición.
* **Conservación de Nombre:** Si el usuario no altera el nombre original, la validación se aprueba de forma transparente.
* **Evaluación On-Submit:** Se valida al hacer clic en `GUARDAR`. Si colisiona con otro modelo preexistente, el sistema emite `MSG-SIT-ERR-137` y conserva los datos en el drawer para corrección.

### `RN-SIT-204`: Integridad Referencial y Restricciones frente a Celdas Operativas Vinculadas
* **Verificación en Botón Papelera:** La verificación de asignación a celdas operativas se ejecuta en caliente al hacer clic sobre el botón de eliminar fila de frecuencia.
* **Bloqueo por Celdas Activas:** Si la frecuencia se encuentra asignada a celdas operativas en servicio, se bloquea la eliminación con `MSG-SIT-ERR-142`.
* **Desbloqueo por Reasignación Previa:** Se autoriza la supresión de la frecuencia únicamente si las celdas vinculadas han sido reasignadas previamente a otro modelo o banda en el inventario.
* **Propagación de Cambios:** Las modificaciones en parámetros numéricos de frecuencias vinculadas a celdas activas actualizan automáticamente los cálculos teóricos de cobertura y PIRE en las celdas respectivas.

### `RN-SIT-205`: Atomicidad Transaccional de la Actualización, Cierre Automático y Refresco de Grilla
* **Transacción Única:** La cabecera del modelo y la reconciliación integral de frecuencias (inserción de nuevas, actualización de modificadas y baja de eliminadas) se persisten bajo una única transacción indivisible. Ante fallos se ejecuta reversión total.
* **Notificación y Cierre:** Al persistirse exitosamente, el sistema despliega el Toast de éxito `MSG-SIT-SUC-015` (*"El modelo de antena ha sido actualizado correctamente."*), cierra el drawer y refresca la grilla principal reflejando los cambios en la fila respectiva, preservando la página y filtros activos.
* **Tolerancia a Errores:** Si ocurre una falla de comunicación, se emite `MSG-SIT-ERR-143` y el formulario permanece abierto preservando la información para reintento.

### `RN-SIT-005`: Segregación de Datos y Multitenancy Compartido
* El catálogo maestro de modelos de antena es un recurso técnico compartido entre Telefónica e Integratel; la facultad de modificación se rige por el permiso RBAC `Editar Modelo Antenas`.

---

## 6. Diagrama de Flujo del Proceso Funcional

```mermaid
flowchart TD
    subgraph S1 ["1. Selección y Apertura en Drawer 'EDITAR MODELO DE ANTENA'"]
        A(["🟢 Inicio: Usuario en grilla de Modelos"]) --> B{"¿Posee permiso 'Editar Modelo Antenas'?"}
        B -- "No" --> C["Opción 'Editar modelo antena' no visible en menú ⋮"]
        C --> D(["🔴 Fin: Sin Permiso"])
        B -- "Sí" --> E["Usuario abre menú contextual ⋮ y pulsa 'Editar modelo antena'"]
        E --> F["Validar existencia del modelo"]
        F --> G{"¿Modelo existe?"}
        G -- "No" --> H["Mostrar error MSG-SIT-ERR-141"]
        H --> I(["🔴 Fin: Registro No Encontrado"])
        G -- "Sí" --> J["Abrir drawer 'EDITAR MODELO DE ANTENA'"]
        J --> K["Precargar Nombre, Proveedor, Tipo y matriz de frecuencias"]
        K --> L{"¿Desea cerrar sin guardar?"}
        L -- "Sí" --> M["Pulsar botón ✕ o clic fuera del drawer"]
        M --> N["Cerrar drawer directamente descartando cambios"]
        N --> O(["🔴 Fin: Edición Cancelada"])
        L -- "No" --> P["Modificar Nombre, Proveedor o Tipo de Antena"]
    end

    subgraph S2 ["2. Gestión de Matriz de Frecuencias"]
        P --> Q{"¿Qué acción realiza en frecuencias?"}
        Q -- "Modificar valores" --> R["Editar parámetros numéricos en filas precargadas"]
        Q -- "Agregar nueva fila" --> S["Pulsar botón 'AGREGAR' e ingresar datos"]
        Q -- "Eliminar fila" --> T{"¿Solo queda 1 fila?"}
        T -- "Sí" --> U["Botón papelera deshabilitado por regla Poka-Yoke"]
        U --> R
        T -- "No" --> V["Pulsar botón papelera en la fila deseada"]
        V --> W{"¿Frecuencia en uso por celdas activas?"}
        W -- "Sí" --> X["Bloquear eliminación con alerta MSG-SIT-ERR-142"]
        X --> R
        W -- "No" --> Y["Remover fila del arreglo dinámico"]
        Y --> Z["Usuario presiona botón 'GUARDAR'"]
        R --> Z
        S --> Z
    end

    subgraph S3 ["3. Validación On-Submit y Persistencia Atómica"]
        Z --> AA{"¿Campos generales completos y válidos?"}
        AA -- "No" --> AB["Resaltar campos en rojo con MSG-SIT-ERR-130..132"]
        AB --> P
        AA -- "Sí" --> AC{"¿Parámetros numéricos válidos en frecuencias?"}
        AC -- "No" --> AD["Resaltar inputs en rojo con MSG-SIT-ERR-133"]
        AD --> R
        AC -- "Sí" --> AE{"¿Frecuencia Superior > Frecuencia Inferior?"}
        AE -- "No" --> AF["Mostrar mensaje MSG-SIT-ERR-135"]
        AF --> R
        AE -- "Sí" --> AG{"¿Ganancia Máxima >= Ganancia Mínima?"}
        AG -- "No" --> AH["Mostrar mensaje MSG-SIT-ERR-136"]
        AH --> R
        AG -- "Sí" --> AI{"¿Nombre modificado duplicado en catálogo?"}
        AI -- "Sí" --> AJ["Bloquear con error de colisión MSG-SIT-ERR-137"]
        AJ --> P
        AI -- "No" --> AK["Persistir atómicamente cabecera y reconciliación de frecuencias"]
        AK --> AL["Desplegar Toast de éxito MSG-SIT-SUC-015"]
        AL --> AM["Cerrar drawer automáticamente"]
        AM --> AN["Refrescar grilla principal mostrando datos actualizados"]
        AN --> AO(["🔴 Fin: Modelo Actualizado con Éxito"])
    end
```

---

## 7. Catálogo de Mensajes del Sistema

### 7.1 Mensaje de Notificación de Éxito
* **`MSG-SIT-SUC-015`**: *"El modelo de antena ha sido actualizado correctamente."*  
  - **Tipo:** Toast flotante superior verde.  
  - **Detonante:** Tras persistir atómicamente la actualización del modelo y sus frecuencias técnicas asociadas (`RN-SIT-205`).

### 7.2 Mensajes de Validación en Línea (Formulario Drawer)
* **`MSG-SIT-ERR-130`**: *"El nombre es requerido"*  
  - **Tipo:** Texto de validación en color rojo bajo el campo `Nombre`.  
  - **Detonante:** Al intentar guardar el formulario habiendo vaciado el nombre del modelo (`RN-SIT-199`).
* **`MSG-SIT-ERR-131`**: *"El proveedor es requerido"*  
  - **Tipo:** Texto de validación en color rojo bajo el selector `Proveedor`.  
  - **Detonante:** Al anular la selección del catálogo de fabricantes (`RN-SIT-199`).
* **`MSG-SIT-ERR-132`**: *"El tipo es requerido"*  
  - **Tipo:** Texto de validación en color rojo bajo el selector `Tipo`.  
  - **Detonante:** Al anular la selección de tipología técnica (`RN-SIT-199`).
* **`MSG-SIT-ERR-133`**: *"Ingrese un valor numérico válido"*  
  - **Tipo:** Texto de validación en color rojo bajo los inputs numéricos de frecuencia.  
  - **Detonante:** Cuando un parámetro queda vacío o se ingresan letras/símbolos inválidos (ej: `¡`) (`RN-SIT-201`).

### 7.3 Mensajes de Error y Bloqueo Backend
* **`MSG-SIT-ERR-134`**: *"Debe registrar al menos un rango de frecuencias para el modelo de antena."*  
  - **Tipo:** Banner de alerta en el drawer.  
  - **Detonante:** Si se fuerza el envío con un arreglo de frecuencias vacío (`RN-SIT-200`).
* **`MSG-SIT-ERR-135`**: *"La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior."*  
  - **Tipo:** Alerta en línea sobre la fila afectada.  
  - **Detonante:** Cuando la cota superior en MHz es menor o igual a la cota inferior (`RN-SIT-202`).
* **`MSG-SIT-ERR-136`**: *"La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi."*  
  - **Tipo:** Alerta en línea sobre la fila afectada.  
  - **Detonante:** Cuando la ganancia directiva máxima es menor a la ganancia mínima configurada (`RN-SIT-202`).
* **`MSG-SIT-ERR-137`**: *"Ya existe un modelo de antena registrado con el nombre especificado: {nombre_modelo}."*  
  - **Tipo:** Notificación Toast roja o banner de error.  
  - **Detonante:** Respuesta del backend (`HTTP 409 Conflict`) ante colisión de nombre con otro modelo distinto (`RN-SIT-203`).
* **`MSG-SIT-ERR-140`**: *"No cuenta con los permisos necesarios para editar modelos de antenas."*  
  - **Tipo:** Notificación de acceso denegado (`HTTP 403 Forbidden`).  
  - **Detonante:** Intento no autorizado de editar el modelo sin el permiso oficial (`RN-SIT-197`).
* **`MSG-SIT-ERR-141`**: *"No se encontró el modelo de antena especificado para edición o fue dado de baja."*  
  - **Tipo:** Notificación de error (`HTTP 404 Not Found`).  
  - **Detonante:** El identificador del modelo no existe en la base de datos (`RN-SIT-198`).
* **`MSG-SIT-ERR-142`**: *"No es posible eliminar la frecuencia porque se encuentra asignada a celdas operativas activas en el inventario."*  
  - **Tipo:** Alerta emergente bloqueante o banner de error al presionar el botón papelera.  
  - **Detonante:** Intento de eliminar una frecuencia vinculada a celdas activas en la red (`RN-SIT-204`).
* **`MSG-SIT-ERR-143`**: *"Ocurrió un error al actualizar el modelo de antena. Intente nuevamente."*  
  - **Tipo:** Notificación de error transaccional (`HTTP 500 Internal Server Error`).  
  - **Detonante:** Falla de conexión o error durante la persistencia de datos (`RN-SIT-205`).

> **Nota de Auditoría sobre Mensajes Descartados:**  
> - `MSG-SIT-CNF-006` (Modal de confirmación al cerrar panel): Descartado formalmente por definición funcional; el drawer se cierra de forma directa sin confirmación.  
> - `MSG-SIT-CNF-007` (Modal de confirmación al eliminar fila): Descartado formalmente; la validación se ejecuta en caliente en el botón papelera bloqueando si tiene celdas o removiendo la fila si no tiene uso.

---

## 8. Criterios de Aceptación y Escenarios BDD (Gherkin)

```gherkin
@HU-SIT-039 @smoke @update @happy_path
Scenario: Modificación exitosa de nombre, fabricante y agregado de nueva frecuencia técnica
  Given que el usuario cuenta con el permiso oficial "Editar Modelo Antenas"
  And se encuentra en la pantalla de Modelos de Antenas
  When hace clic en el menú contextual "⋮" de la fila con modelo "Antena xyz"
  And selecciona la opción "Editar modelo antena"
  Then se despliega el panel lateral "EDITAR MODELO DE ANTENA" precargando los datos vigentes
  When el usuario actualiza el campo Nombre a "Antena xyz abc"
  And cambia el Proveedor seleccionado a "ANDREW"
  And pulsa el botón "AGREGAR"
  And diligencia en la nueva fila: Inferior "10", Superior "11", Haz Vert "22", Haz Horiz "22", Gan Min "21", Gan Max "22"
  And pulsa el botón "GUARDAR"
  Then el sistema persiste de forma atómica la cabecera y reconcilia las frecuencias
  And despliega el Toast de éxito "El modelo de antena ha sido actualizado correctamente." (MSG-SIT-SUC-015)
  And el panel lateral se cierra automáticamente
  And la grilla principal refleja de inmediato los cambios mostrando "Antena xyz abc" con proveedor "ANDREW"

@HU-SIT-039 @validation @frontend_blocking @negative
Scenario: Bloqueo preventivo en drawer al vaciar campos obligatorios o ingresar datos no numéricos
  Given que el usuario tiene abierto el panel "EDITAR MODELO DE ANTENA"
  When borra la totalidad del texto en el campo Nombre
  And en una fila de frecuencia ingresa caracteres no numéricos "¡"
  And pulsa el botón "GUARDAR"
  Then el sistema detiene el submit sin invocar al servidor
  And resalta el campo Nombre con el mensaje "El nombre es requerido" (MSG-SIT-ERR-130)
  And resalta el input de frecuencia afectado con "Ingrese un valor numérico válido" (MSG-SIT-ERR-133)

@HU-SIT-039 @validation @rf_logic @negative
Scenario: Validación de consistencia lógica en cotas de frecuencia y ganancias
  Given que el usuario se encuentra editando las frecuencias de un modelo
  When en una fila ingresa Frecuencia Inferior "1800" y Frecuencia Superior "1700"
  And pulsa el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La frecuencia superior debe ser estrictamente mayor que la frecuencia inferior." (MSG-SIT-ERR-135)
  When corrige la frecuencia e ingresa Ganancia Mínima "25" y Ganancia Máxima "18"
  And pulsa el botón "GUARDAR"
  Then el sistema bloquea el guardado y despliega "La ganancia máxima dBi debe ser mayor o igual a la ganancia mínima dBi." (MSG-SIT-ERR-136)

@HU-SIT-039 @validation @uniqueness @negative
Scenario: Intento de actualización con nombre colisionante con otro modelo distinto
  Given que existe en el catálogo un modelo con nombre "AAU5356" con ID 200
  And el usuario edita el modelo "Antena xyz" con ID 105
  When modifica el Nombre ingresando "aau5356"
  And pulsa el botón "GUARDAR"
  Then el sistema detecta la colisión de unicidad excluyendo el ID 105
  And despliega el mensaje de error "Ya existe un modelo de antena registrado con el nombre especificado: aau5356." (MSG-SIT-ERR-137)
  And el panel lateral permanece abierto conservando las modificaciones para su corrección

@HU-SIT-039 @integrity @cells @negative
Scenario: Bloqueo de eliminación de frecuencia técnica en uso por celdas activas
  Given un modelo de antena con una frecuencia asignada a 5 celdas operativas en red
  When el usuario pulsa el ícono de papelera para eliminar dicha frecuencia
  Then el sistema ejecuta la validación de uso en caliente
  And detecta que la frecuencia está en uso por celdas operativas activas
  And bloquea la eliminación emitiendo "No es posible eliminar la frecuencia porque se encuentra asignada a celdas operativas activas en el inventario." (MSG-SIT-ERR-142)
  And la fila de frecuencia se mantiene visible en el formulario

@HU-SIT-039 @ui @cancellation
Scenario: Cancelación directa del panel sin confirmación interactiva
  Given que el usuario se encuentra en el panel "EDITAR MODELO DE ANTENA" y ha modificado datos
  When hace clic sobre el botón de cierre "✕" o en el fondo bloqueante
  Then el panel se cierra inmediatamente sin mostrar alertas ni cuadros de diálogo
  And los cambios no guardados se descartan sin alterar el catálogo

@HU-SIT-039 @security @rbac @negative
Scenario: Bloqueo de funcionalidad para usuario sin privilegios
  Given que un usuario no tiene configurado el permiso "Editar Modelo Antenas" en su perfil
  Then la opción "Editar modelo antena" no se visualiza en el menú contextual de fila
  When intenta invocar directamente el servicio de actualización
  Then el sistema rechaza la petición con "No cuenta con los permisos necesarios para editar modelos de antenas." (MSG-SIT-ERR-140)
```

---

## 9. Matriz de Trazabilidad de Requerimientos

| Requerimiento Funcional | Componente UI / Proceso | Reglas de Negocio Asociadas | Mensajes Involucrados | Criterio de Aceptación BDD |
| :--- | :--- | :--- | :--- | :--- |
| **Acceso a Edición y RBAC** | Menú contextual `⋮` (Opción Editar) | `RN-SIT-197`, `RN-SIT-185` | `MSG-SIT-ERR-140` | `Scenario: Modificación exitosa de nombre...`, `Scenario: Bloqueo de funcionalidad para usuario...` |
| **Precarga de Datos en Drawer** | Drawer EDITAR MODELO DE ANTENA | `RN-SIT-198` | `MSG-SIT-ERR-141` | `Scenario: Modificación exitosa de nombre...` |
| **Obligatoriedad de Atributos** | Inputs Nombre, Proveedor, Tipo | `RN-SIT-199` | `MSG-SIT-ERR-130..132` | `Scenario: Bloqueo preventivo en drawer...` |
| **Cardinalidad de Frecuencias** | Grilla Frecuencias y Botón AGREGAR | `RN-SIT-200`, `RN-SIT-201` | `MSG-SIT-ERR-133..134` | `Scenario: Modificación exitosa de nombre...` |
| **Consistencia Lógica RF** | Inputs Frecuencias y Ganancias | `RN-SIT-202` | `MSG-SIT-ERR-135..136` | `Scenario: Validación de consistencia lógica en cotas...` |
| **Unicidad de Nombre (Excluyente)**| Input Nombre y Botón GUARDAR | `RN-SIT-203` | `MSG-SIT-ERR-137` | `Scenario: Intento de actualización con nombre colisionante...` |
| **Integridad con Celdas Activas** | Botón papelera en fila frecuencia | `RN-SIT-204` | `MSG-SIT-ERR-142` | `Scenario: Bloqueo de eliminación de frecuencia técnica...` |
| **Persistencia Atómica y Refresco**| Transacción Backend y Grilla | `RN-SIT-205` | `MSG-SIT-SUC-015`, `MSG-SIT-ERR-143` | `Scenario: Modificación exitosa de nombre...` |
| **Cierre Directo sin Confirmación**| Botón '✕' y Fondo Bloqueante | Definición funcional | N/A (Descarte directo) | `Scenario: Cancelación directa del panel sin confirmación...` |

---

## 10. Evidencias Visuales y Referencias de Pantalla

### Referencia Visual 01: Grilla Maestra con Menú de Acciones Desplegado
* **Ubicación:** `assets/vista_modelo_antenas_boton_acciones_desplegado.png`
* **Descripción:** Bandeja principal de `Modelo Antenas` mostrando el menú flotante desplegado en la columna Acción con las opciones `Editar modelo antena` (ícono de lápiz) y `Ver Frecuencias` (ícono de lista).

### Referencia Visual 02: Drawer de Edición con Validaciones de Campos Obligatorios
* **Ubicación:** `assets/vista_modelo_antenas_con_validaciones_campos.png`
* **Descripción:** Panel lateral drawer `EDITAR MODELO DE ANTENA` con comportamiento reactivo de error al presionar GUARDAR con campos vacíos o datos no numéricos, mostrando bordes rojos y mensajes `"El nombre es requerido"` (`MSG-SIT-ERR-130`) y `"Ingrese un valor numérico válido"` (`MSG-SIT-ERR-133`).

### Referencia Visual 03: Drawer de Edición con Formulario Completo y Datos Validados
* **Ubicación:** `assets/vista_modelo_antenas_edicion.png`
* **Descripción:** Panel lateral drawer completamente diligenciado con Nombre = `Antena xyz abc`, Proveedor = `ANDREW`, Tipo = `SECTORIAL X/Y/Z` y 3 filas de frecuencias debidamente capturadas con parámetros numéricos válidos listas para guardar.

