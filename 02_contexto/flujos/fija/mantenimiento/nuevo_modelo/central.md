---
title: "Flujo Operativo de Mantenimiento de Central"
domain: "fija"
subdomain: "mantenimiento/nuevo_modelo"
route: "pqt_mcentral"
controller: "controllers/cf_mantenimiento/C_central.php"
view: "views/vf_mantenimiento/v_central.php"
model: "models/mf_mantenimiento/m_central.php"
rbac_permission: "ID_PERMISO_HIJO_CENTRAL"
parent_flow: "02_contexto/flujos/fija/mantenimiento/nuevo_modelo.md"
child_flows: []
child_stories: []
updated_at: "2026-10-07"

permission_db_id: 199
fg_modulo: 4
flow_id: "FL-FIJ-MANT-CENTRAL"
version: "1.0.0"
status: "IN_REVIEW"
---

# Flujo Operativo de Mantenimiento de Central

> **Identificador del Flujo:** `FL-FIJ-MANT-CENTRAL`  
> **Dominio de Negocio:** `fija` (Red Fija)  
> **Sistema Orquestador:** `Plan Obra 2.0` / `HubLean`  
> **Controlador PHP Real:** `controllers/cf_mantenimiento/C_central.php`  
> **Vista PHP Real:** `views/vf_mantenimiento/v_central.php`  
> **Modelo SQL Real:** `models/mf_mantenimiento/m_central.php`  
> **Ruta HTTP Acceso:** `pqt_mcentral`  
> **Reglas de Negocio Asociadas:** `RN-GLO-001, RN-GLO-002, RN-FIJ-001`

---


## 1. Descripción Ejecutiva y Propósito de Negocio

El flujo de **Mantenimiento de Centrales** gestiona el catálogo maestro de Centrales (MDF, Nodos, MDU, Headends), que constituyen la entidad física y geográfica pivote de toda la operación de Red Fija. La Central define la demarcación territorial de las obras, la asignación predeterminada de la Empresa Colaboradora (EECC), la adscripción a Jefaturas y Regiones operativas, y la resolución GIS por coordenadas para la factibilidad técnica en proyectos SISEGO y Paquetizados.

---

## 2. Diagrama Macro del Proceso (Mermaid)

```mermaid
flowchart TD
    Inicio(["🟢 Inicio: Acceso a Consola Mantenimiento de Centrales"]) --> CargarVista["Cargar Consola de Centrales (#pqt_mcentral)"]
    CargarVista --> ConsultarTabla["Consultar Catálogo de Centrales en Grilla Central"]
    ConsultarTabla --> DecisionOperacion{"¿Qué gestión requiere el operador?"}

    DecisionOperacion -->|"Registrar Nueva Central"| AbrirModalRegistro["Desplegar Formulario de Alta (#modalRegistrarCentral)"]
    AbrirModalRegistro --> IngresarDatos["Ingresar Descripción, Código, Tipo, Coordenadas, Zonal, EECC y Jefatura"]
    IngresarDatos --> ValidarCodigo{"¿Código de Central Duplicado?"}
    ValidarCodigo -->|"Sí"| AlertaCodigo["Notificar Código de Central Existente (pqt_validCod)"]
    ValidarCodigo -->|"No"| GuardarRegistro["Confirmar Registro de Central (createCentral)"]
    GuardarRegistro --> FinRegistro(["🟢 Nueva Central Registrada Exitosamente"])

    DecisionOperacion -->|"Reasignar EECC Predeterminada"| AbrirModalEdicion["Desplegar Formulario de Edición (#modalEditarCentral)"]
    AbrirModalEdicion --> CambiarEECC["Seleccionar Nueva EECC Responsable (#selectEECC2)"]
    CambiarEECC --> GuardarEdicion["Guardar Actualización (editarCentral)"]
    GuardarEdicion --> FinEdicion(["🟢 EECC Predeterminada Actualizada Exitosamente"])
```

---

## 3. Matriz de Componentes UI y Acciones de Interfaz

| Elemento Visual | Tipo / Selector ID | Acción / Evento | Lógica de Negocio y Resultado Esperado |
| :--- | :--- | :--- | :--- |
| Botón AGREGAR REGISTRO | `.btnAgregar` | `click` | Despliega modal `#modalRegistrarCentral` para el alta de una nueva central. |
| Buscador General | `#data-table_filter` | `input` | Filtra dinámicamente las centrales por código, descripción, zonal o EECC. |
| Tabla Central de Centrales | `#data-table` | `render` | Muestra columnas: `Descripcion`, `Codigo`, `Tipo`, `Zonal`, `EECC`, `Jefatura`, `Region` y `Acción`. |
| Botón Editar | `.btn-warning` | `click` | Abre modal `#modalEditarCentral` precargando los atributos de la central seleccionada. |
| Campo Descripción (Registro) | `#txtCentral` | `input` | Recibe el nombre o descripción funcional de la central. |
| Campo Código (Registro) | `#txtCodigoCentral` | `input` | Identificador alfanumérico único de 4 a 6 caracteres. Valida duplicidad (`pqt_validCod`). |
| Selector Tipo Central | `#selectTipoCentral` | `change` | Asigna el tipo funcional de la central (MDF, Nodo, MDU, Headend). |
| Campo Coordenadas | `#txtCoordenadas` | `input` | Recibe Latitud/Longitud geográficas para la resolución GIS de cobertura. |
| Campo Código SISEGO | `#txtNumSisego` | `input` | Vincula la central al código de nodo del sistema SISEGO. |
| Selector Zonal | `#selectZonal` | `change` | Determina la Zonal geográfica responsable de la central. |
| Selector EECC | `#selectEECC` | `change` | Asigna la Empresa Colaboradora predeterminada para obras en la central. |
| Selector Jefatura | `#cmbJefatura1` | `change` | Asigna la Jefatura operativa del territorio. |
| Botón Guardar Registro | `#formAddCentral #btnSave` | `click` | Inserta la central en la base de datos y refresca la grilla `#contTabla`. |
| Selector EECC (Edición) | `#selectEECC2` | `change` | Permite actualizar la contrata EECC predeterminada manteniendo el código inmutable. |
| Botón Guardar Edición | `#formEditCentral #btnEdit` | `click` | Persiste los cambios de la central en la matriz de infraestructura. |

---

## 4. Diagrama de Secuencia E2E (Orquestación Funcional)

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Operador de Infraestructura Red Fija
    participant Vista as Consola Mantenimiento Centrales
    participant Orquestador as Orquestador Backend Centrales
    participant Modelo as Modelo Transaccional Centrales
    participant BD as Base de Datos Central (obra2.0)

    Operador->>Vista: Accede a la ruta /pqt_mcentral
    Vista->>Orquestador: Cargar vista y verificar permiso RBAC ID 317 (Padre 241)
    Orquestador->>Modelo: Consultar catálogo completo de Centrales, Tipos, Zonales y EECC
    Modelo->>BD: Ejecutar consultas de infraestructura
    BD-->>Modelo: Retornar tabla de centrales
    Modelo-->>Orquestador: Entrega colección estructurada
    Orquestador-->>Vista: Renderiza la tabla central #data-table

    alt Registro de Nueva Central
        Operador->>Vista: Presiona 'AGREGAR REGISTRO' (#modalRegistrarCentral)
        Vista-->>Operador: Muestra formulario de registro de central
        Operador->>Vista: Completa datos, coordenadas y presiona 'Save changes'
        Vista->>Orquestador: Transmitir alta de central (createCentral)
        Orquestador->>Modelo: Validar no duplicidad de código (existeCodigoCentral)
        alt Código Disponible
            Modelo->>BD: Insertar registro de la nueva central
            BD-->>Modelo: Confirmar inserción exitosa
            Modelo-->>Orquestador: Retornar catálogo actualizado
            Orquestador-->>Vista: Cerrar modal y refrescar grilla #contTabla
        else Código Duplicado
            Modelo-->>Orquestador: Notificar código existente
            Orquestador-->>Vista: Mostrar mensaje de observación en formulario
        end
    end
```

---

## 5. Reglas de Negocio, Impacto en Procesos Cruzados y Excepciones

### 5.1 Importancia de la Central en Procesos Cruzados de Negocio
1. **Determinación de EECC Predeterminada para Obras:** Todo Itemplan creado hereda automáticamente la EECC asignada a su Central emisora.
2. **Resolución Geográfica y GIS (SISEGO):** La Central y sus coordenadas geográficas (`txtCoordenadas`) son consultadas asíncronamente en el registro de obras (`getCentralPorCoordenadas`) para validar factibilidad técnica.
3. **Imputación de Costos por Jefatura/Zonal:** La Central es el pivote presupuestal que consolida el gasto por Jefatura y Región (LIMA / PROVINCIA).

### 5.2 Reglas de Negocio Vinculadas
- **RN-FIJ-032 (Unicidad del Código de Central):** El código alfanumérico identificador de una Central debe ser estrictamente único en la plataforma.
- **RN-FIJ-033 (Inmutabilidad Geográfica en Edición):** Al editar una Central, el código, zonal y jefatura quedan congelados (`disabled`), permitiendo únicamente la reasignación de la Empresa Colaboradora (EECC) predeterminada.
- **Control de Acceso RBAC:** El acceso a la consola `/pqt_mcentral` requiere el permiso activo `318` o `317` asignado bajo la jerarquía del Permiso Padre `241` en el módulo de Mantenimiento (`ID_MODULO_MANTENIMIENTO`).
