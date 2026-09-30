---
flow_id: "SUBFLUJO-HUB-010-05"
domain: "fija"
subdomain: "hublean"
status: "IN_REVIEW"
module: "Mantenimiento"
title: "Sub-Flujo 05: Auditoría y Reporte de Firmas Digitales (Pestañas 8 y 9)"
route: "getAdmUsuario#tabReporteFirma"
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
participants:
  - "Administrador de Sistema / Roles RBAC"
  - "Sistema PlanObra HubLean"
parent_flow: "administracion_usuarios.md"
child_flows: []

child_stories:
  - "HU-FIJ-073"
---

# Sub-Flujo 05: Auditoría y Reporte de Firmas Digitales (Pestañas 8 y 9)

## 1. Objetivo y Alcance

### 1.1 Objetivo
Especificar el flujo de auditoría y verificación visual de firmas digitales manuscritas cargadas para los usuarios de Fija y +Despliegue a través de las Pestañas 8 y 9 de la consola HubLean.

### 1.2 Alcance por Pestañas
1. **Pestaña 8: Reporte de Firmas Fija (`#tabReporteFirma`)**: Dispara `Consultar Avance de Firmas Digitales` $\rightarrow$ Carga `#contTnblFirma` con el listado de usuarios, roles asignados y vista previa de firma en Fija.
2. **Pestaña 9: Reporte de Firmas (+ Despliegue) (`#tabReporteFirmaDespliegue`)**: Dispara `Consultar Firmas Registradas en Sistema` $\rightarrow$ Carga `#contTnblFirmaDespliegue` con la auditoría de firmas registradas para las obras de +Despliegue.

---

## 2. Diagrama de Secuencia Operativa (Mermaid)

```mermaid
flowchart TD
    A["🟢 Inicio: Selección de Pestañas 8 o 9 de Firmas Digitales"] --> B{"❓ ¿Pestaña Seleccionada?"}
    B -- "Pestaña 8: Reporte Firmas (Fija)" --> C1["Consultar Avance de Firmas Digitales y Cargar Grilla #contTnblFirma"]
    B -- "Pestaña 9: Reporte Firmas (+Despliegue)" --> C2["Consultar Firmas Registradas en Sistema y Cargar Grilla #contTnblFirmaDespliegue"]
    
    C1 --> D1["Visualización de Grilla con Imagen de Firma y Rol Fija"]
    C2 --> D2["Visualización de Grilla con Imagen de Firma y SubProyectos +Despliegue"]
```

---

## 3. Matriz de Componentes Físicos 1:1

| ID Elemento HTML | Etiqueta / Nombre Campo | Tipo Componente | Evento / Controlador |
| :--- | :--- | :--- | :--- |
| `#contTnblFirma` | Contenedor Firmas Fija | Div Wrapper | Invocación `Consultar Avance de Firmas Digitales` |
| `#contTnblFirmaDespliegue` | Contenedor Firmas +Despliegue | Div Wrapper | Invocación `Consultar Firmas Registradas en Sistema` |

### 3.3 Estructura de Campos Exportados (Matriz Consolidada Excel / CSV)

| Columna | Campo BD / Origen | Descripción del Campo | Valor de Negocio y Trazabilidad |
|:---:|---|---|---|
| 1 | `usuario` | Nombre de usuario / Login ID | Identificador del operador. |
| 2 | `nombre_completo` | Nombres y Apellidos | Nombre del titular de la firma. |
| 3 | `empresa` | Empresa Colaboradora | Contratista asignada. |
| 4 | `rol` | Rol de Firma | Rol autorizado para estampar firma en actas. |
| 5 | `estado_firma` | Estado de carga | Indicador (1: FIRMA REGISTRADA / 0: PENDIENTE). |


---

## 4. Escenarios BDD de Comprobación Funcional

```gherkin
Característica: Auditoría de Firmas Digitales Manuscritas para Actas y Aprobaciones
  Como Supervisor de Obras / Administrador
  Quiero auditar las firmas digitales cargadas por los usuarios en Fija y +Despliegue
  Para verificar que los responsables autorizados cuenten con firma activa para aprobar actas.

  Escenario: Auditoría exitosa de firmas en Fija
    Dado que el Administrador hace clic en la Pestaña 8 "Reporte de Firmas (Fija)"
    Cuando la vista invoca Consultar Avance de Firmas Digitales
    Entonces se presenta la tabla con los nombres, roles y la vista previa del archivo de firma manuscrita (.png / .jpg).
```


---

### Historias Hijas Derivadas (INVEST)
- **`HU-FIJ-073`**: Reporte Consolidado de Firmas Digitales HubLean (Estado: Draft)
