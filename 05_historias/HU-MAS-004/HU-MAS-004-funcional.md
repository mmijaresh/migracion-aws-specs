---
id: HU-MAS-004
title: "Especificación Funcional: Parametrización Técnica Móvil y Control de Cupos por Fase Anual"
domain: mas_despliegue
status: Validado_Funcional
last_updated: 2026-10-07
---

# HU-MAS-004 -- Especificación Funcional: Parametrización Técnica Móvil y Control de Cupos por Fase Anual

> **Audiencia:** Product Owners, Analistas Funcionales, QA.  
> **Módulo:** Modal Configuración → Tab 1 "Datos del Sub-Proyecto"  
> **Estado:** Validado Funcional  
> **Última Actualización:** 2026-10-07  

---

## 1. Declaración de la Historia

**Como** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE`)  
**Quiero** Configurar los atributos esenciales del subproyecto móvil (Proyecto, Nombre, Tipo Planta, SLA, Promotor, Estaciones sin Ancla) y parametrizar los cupos máximos de Itemplans por fase anual  
**Para** Establecer los límites de capacidad operativa anuales y garantizar la correcta tipificación técnica de las obras celulares de Más Despliegue.

---

## 2. Descripción del Requerimiento

### 2.1 Campos del Tab 1: "Datos del Sub-Proyecto"

| Campo | Tipo de Control | Obligatorio | Comportamiento |
| :--- | :--- | :---: | :--- |
| **PROYECTO** | Selector desplegable | Sí | Lista de proyectos activos de Más Despliegue |
| **SUBPROYECTO** | Input de texto | Sí | Nombre del subproyecto; aplica trim y validación UTF-8 |
| **TIPO PLANTA** | Selector desplegable | Sí | Catálogo cerrado de clasificaciones técnicas de planta móvil |
| **TIEMPO (SLA)** | Selector cerrado | Sí | Valores restringidos: 30 days / 60 days / 90 days |
| **PROMOTOR** | Selector desplegable | Sí | Área promotora solicitante (catálogo cerrado) |
| **ESTACIONES** | Selector múltiple | Sí | Catálogo de estaciones técnicas de Más Despliegue. **Ninguna estación tiene categoría de Estación Ancla** |

### 2.2 Tabla de Control de Cupos: "Cantidad de Itemplan por Fase"

| Columna | Modo Lectura (Fases pasadas) | Modo Edición (Fase activa 2026) |
| :--- | :--- | :--- |
| **Fase** | Año histórico (2023, 2024, 2025...) | Año en curso (2026) |
| **Cant Planificada** | Solo lectura / guion "-" | Campo editable (entero positivo ≥ 0) |
| **Cant Registrada** | Contador histórico inmutable | Contador reactivo acumulado en tiempo real |

### 2.3 Regla Crítica de Bloqueo (`RN-MAS-014`)

> Si `Cant Registrada >= Cant Planificada` para la fase activa → el sistema **bloquea la creación de nuevos Itemplans** en este subproyecto hasta que el administrador amplíe la cuota.

---

## 3. Reglas de Negocio

| Código | Nombre | Condición |
| :--- | :--- | :--- |
| `RN-GLO-001` | Auditoría | Todo cambio en parámetros genera evento delta |
| `RN-MAS-001` | Integridad | Proyecto y Subproyecto deben pertenecer al dominio Más Despliegue |
| `RN-MAS-014` | Control de Cupos Bloqueante | Si Cant_Registrada >= Cant_Planificada → bloqueo transaccional |

---

## 4. Flujo Operativo

```mermaid
flowchart TD
    Start(["🟢 Admin hace clic en Editar un subproyecto ACTIVO"]) --> OpenModal["Abre modal de configuración en Tab 1"]
    OpenModal --> FillData["Completa/modifica: Proyecto, Subproyecto, Tipo Planta, SLA, Promotor, Estaciones"]
    FillData --> FillQuotas["Modifica Cant Planificada de la fase activa 2026"]
    FillQuotas --> ValidateQuota{"¿Cant Planificada >= Cant Registrada?"}
    ValidateQuota -- "No" --> ShowQuotaError["Mostrar MSG-MAS-ERR-007: cuota inválida"]
    ShowQuotaError --> FillQuotas
    ValidateQuota -- "Sí" --> NavigateTabs["Navega a Tab 2 (Firmas) o Tab 3 (Opciones)"]
    NavigateTabs --> SaveGlobal["Presiona 'Guardar' global del modal (→ HU-MAS-007)"]
    SaveGlobal --> End(["🔴 Configuración guardada y grilla actualizada"])
```

---

## 5. Criterios de Aceptación BDD

```gherkin
@HU-MAS-004 @smoke @happy_path
Escenario: Configuración de cupo anual para la fase activa 2026
  Dado que el usuario edita un subproyecto móvil en Tab 1 "Datos del Sub-Proyecto"
  Cuando ingresa una cantidad planificada de 120 obras para la fase "2026" y navega a guardar
  Entonces el sistema persiste el cupo y habilita obras hasta ese límite

@HU-MAS-004 @negative @capacity
Escenario: Bloqueo al superar el cupo planificado en registro de obra
  Dado un subproyecto con 50 obras registradas y cupo planificado de 50
  Cuando un gestor intenta crear un nuevo Itemplan en este subproyecto
  Entonces el sistema bloquea el alta emitiendo MSG-MAS-014

@HU-MAS-004 @readonly
Escenario: Fases históricas solo lectura
  Dado que el usuario visualiza la tabla de cupos
  Entonces las fases anteriores a 2026 muestran guion en "Cant Planificada" sin edición
```
