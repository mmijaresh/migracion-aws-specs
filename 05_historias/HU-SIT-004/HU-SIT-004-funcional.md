---
id: HU-SIT-004-funcional
title: Especificación Funcional -- Edición y Actualización de Atributos de Código Único
epic: Gestión y Consulta Individual de Códigos Únicos
domain: sites_inventory
bounded_context: gestion_codigos_unicos
shared_dependencies:
  - usuarios
prerequisites:
  - HU-SIT-001
  - HU-SIT-003
applicable_business_rules:
  - RN-SIT-006
  - RN-SIT-013
  - RN-SIT-014
  - RN-SIT-015
  - RN-SIT-016
  - RN-SIT-017
  - RN-SIT-018
  - RN-SIT-020
  - RN-SIT-024
  - RN-SIT-025
  - RN-SIT-026
  - RN-SIT-027
  - RN-SIT-028
  - RN-SIT-029
  - RN-SIT-030
  - RN-SIT-031
status: Ready_for_Development
priority: High
---

# HU-SIT-004 -- Especificación Funcional
## Edición y Actualización de Atributos de Código Único

---

## 1. Declaración de la Historia de Usuario

* **Como:** Gestor de Infraestructura / Administrador de Sitios (`ROLE_ADMIN`, `ROLE_DESPLIEGUE_MOVIL_GESTOR`, `ROLE_PLANNING`, `ROLE_GESTOR_DESMONTAJE`).
* **Quiero:** Modificar la información técnica, física, de ubicación, situación operativa y componentes de un sitio existente en el inventario mediante un formulario interactivo con permisos granulares por sección y campo.
* **Para:** Mantener sincronizada la ficha técnica del sitio ante adendas contractuales, replanteos de ingeniería en campo o ceses de operación (bajas), garantizando la integridad de los datos y un registro inmutable de auditoría para sustentar revisiones regulatorias.

---

## 2. Justificación y Necesidad de Negocio

A lo largo del ciclo de vida de una estación de telecomunicaciones ocurren modificaciones físicas (aumento de altura de torre, cambio de medio de transmisión), contractuales (renovaciones de propietario de terreno) o transiciones operativas (bajas temporales o definitivas).
El módulo de edición proporciona:
1. **Permisos Granulares:** Restricción de campos según el rol operativo (un analista de planeamiento no modifica contratos; un gestor de desmontaje administra switches de baja).
2. **Inmutabilidad Condicional:** Protección del nombre del sitio si ya registra obras activas en el Plan de Obras para prevenir inconsistencias en contratos marco.
3. **Trazabilidad Completa (LogDetails):** Registro automático e inalterable de cada modificación (quién, cuándo, valor anterior y nuevo).
4. **Validación Transversal:** Reevaluación integral de las tres pestañas al momento de actualizar.

---

## 3. Matriz de Controles y Permisos de Edición

### 3.1 Pestaña 1: Resumen en Edición
* **Situación Sitio:** Switches de `Estado Global` (`Activo` / `Inactivo`) y `Operatividad Global` (`Operativo` / `Inoperativo`) editables exclusivamente por usuarios autorizados (`ROLE_ADMIN`, `ROLE_GESTOR_DESMONTAJE`).
* **Estación General:**
  * `Nombre de Estación`: Editable solo si no posee obras activas (`RN-SIT-027`).
  * `Tipo de estación`, `Medio Tx`, `Tipo de Adquisición`, `Propietario Servicio`: Modificables según catálogo.
  * `Fecha de Baja de Sitio`: Editable cuando el sitio entra en cese operativo.
* **Ubicación Territorial:** Coordenadas y UBIGEO editables con revalidación de límites geográficos de Perú.

### 3.2 Pestaña 2: Torre en Edición
* `Tipo de Torre`, `Altura de Torre` (validada $> 0.0$), `Tipo de Mimetizado`: Editables por perfiles técnicos y de infraestructura.

### 3.3 Pestaña 3: Propietario en Edición
* Matriz de Titularidad (Terreno, Torre, Energía, Contenedor, Mimetizado): Actualizable ante cambios de concesión o cesión de infraestructura.

---

## 4. Catálogo Detallado de Reglas de Negocio

### `RN-SIT-027` -- Inmutabilidad Condicional de Nombre de Estación
Si el sitio registra un Itemplan en estado activo (`REGISTRADO`, `EN OBRA`, `PDT. OC`) en el Plan de Obras, el campo `Nombre de Estación` permanece bloqueado en solo lectura (`MSG-SIT-ERR-006`).

### `RN-SIT-028` -- Permisos Granulares por Sección y Rol
El sistema aplica control de acceso granular por campo y pestaña de acuerdo con la matriz de roles y perfiles corporativa.

### `RN-SIT-029` -- Control de Transición de Situación Operativa
Toda modificación que cambie el estado a `Inactivo` o `Inoperativo` requiere el ingreso obligatorio de una justificación técnica en el formulario.

### `RN-SIT-030` -- Bitácora Detallada de Auditoría (LogDetails)
Cada actualización persiste un registro histórico con el valor anterior, valor nuevo, usuario responsable, IP y timestamp UTC.

### `RN-SIT-031` -- Notificación Toast Post-Actualización
Al confirmar la actualización, el sistema cierra el panel, regresa a la grilla y muestra el Toast: *"El código unico se ha actualizado correctamente."* (`MSG-SIT-SUC-001`).

---

## 5. Flujo Operativo de Edición

```mermaid
flowchart TD
    subgraph S1 ["1. Acceso"]
        A(["🟢 Inicio: Grilla de Sitios"]) --> B["Hacer clic en acción: Editar Sitio"]
        B --> C["Cargar Formulario con Datos Actuales"]
    end

    subgraph S2 ["2. Evaluación de Permisos"]
        C --> D{"¿Sitio registra obras activas en Plan de Obras?"}
        D -->|Sí| E["Bloquear campo Nombre de Estación (Solo Lectura)"]
        D -->|No| F["Habilitar edición de Nombre de Estación"]
        E --> G["Habilitar campos permitidos según Rol del Usuario"]
        F --> G
    end

    subgraph S3 ["3. Modificación y Guardado"]
        G --> H["Usuario modifica atributos en Resumen, Torre o Propietario"]
        H --> I["Pulsar botón: ACTUALIZAR"]
        I --> J{"¿Validación transversal conforme en 3 pestañas?"}
        J -->|No| K["Resaltar campos infractores: MSG-SIT-ERR-005"]
        J -->|Sí| L["Persistir cambios y registrar Deltas en Auditoría"]
        L --> M["Cerrar Formulario y emitir Toast: MSG-SIT-SUC-001"]
        M --> N(["🟢 Fin: Sitio Actualizado"])
    end
```

---

## 6. Prototipo y Especificación de Interfaz To-Be

* Formulario de edición con estilo de modal lateral o centralizado.
* Campos no modificables mostrados con estilo de fondo gris tenue y candado descriptivo.
* Pestaña adicional o botón flotante `Ver Auditoría` para consultar el historial de cambios del sitio.

---

## 7. Escenarios de Negocio y Casos de Excepción

### 7.1 Escenario Óptimo: Ajuste de Altura de Torre por Replanteo
El gestor abre el sitio `CIUDAD_BLANCA_1`, navega a la pestaña `Torre`, cambia la altura de 36.0m a 42.0m, ingresa la justificación y pulsa `ACTUALIZAR`. El sistema persiste el cambio, registra el delta en la bitácora y emite el Toast de éxito.

### 7.2 Escenario de Bloqueo por Nombre Inmutable
El usuario intenta modificar el nombre de una estación que actualmente cuenta con una obra en ejecución en Más Despliegue. El campo se visualiza deshabilitado y el tooltip indica que no puede alterarse por tener obras activas asociadas.

---

## 8. Criterios de Aceptación Funcionales (BDD Gherkin)

```gherkin
# language: es
@dominio_sites_inventory @funcional @gestion_codigos_unicos
Característica: Edición y Actualización de Atributos de Código Único

  @smoke @happy_path
  Escenario: Modificación exitosa de atributos con registro de auditoría
    Dado que el usuario autorizado accede a editar un sitio existente
    Cuando actualiza datos técnicos en la pestaña "Torre"
    Y presiona "ACTUALIZAR"
    Entonces los cambios se guardan exitosamente
    Y se genera el registro en la bitácora de auditoría histórica
    Y se visualiza el Toast "El código unico se ha actualizado correctamente."

  @negative @nombre_bloqueado
  Escenario: Restricción de cambio de nombre en sitio con obras en curso
    Dado que el sitio tiene una obra activa vinculada
    Cuando el usuario ingresa al formulario de edición
    Entonces el campo de nombre de estación se encuentra bloqueado
    Y el sistema impide su edición protegiendo la integridad contractual
```

---

## 9. Evidencias Visuales As-Is

* Formulario de edición homologado con la captura de visualización de detalle y formulario base en `04_borradores/HU-SIT-004/`.

---

## 10. Dependencias y Quality Gates Funcionales

### 10.1 Dependencias del Negocio
* **Entrada:** Existencia del sitio en el inventario (`HU-SIT-001` o `HU-SIT-003`).
* **Salida:** Sincronización de atributos actualizada para consultas y reportes (`HU-SIT-012`).

### 10.2 Quality Gates de Aceptación Funcional
* [x] Verificación de la regla de inmutabilidad condicional de nombre de sitio ante obras activas.
* [x] Generación mandatoria de bitácora de auditoría con registro de valores anteriores y nuevos.
