---
id: HU-FIJ-016
title: "Especificación Funcional: Registro Individual de Itemplan O&M - Acceso RBAC Permiso 405 y Filtro de Gerencias"
domain: fija
bounded_context: operaciones_mantenimiento
applicable_business_rules:
  - RN-GLO-002
  - RN-FIJ-034
  - RN-FIJ-039
status: DoR_Ready
last_updated: 2026-09-17
---

# HU-FIJ-016 — Especificación Funcional: Registro Individual de Itemplan O&M (Permiso 405 y Filtro Gerencias)

## 1. Identificación y Actores

- **Código:** HU-FIJ-016
- **Módulo:** Plan de Obras -> Operaciones y Mantenimiento -> Registro de Obra O&M
- **Actores:**
  - **Gestor Integratel / Registrador de Averías:** Personal operativo de mantenimiento responsable de registrar eventos de cortes, siniestros y mantenimientos de planta externa.
  - **Gestor de Operaciones y Mantenimiento:** Supervisor del área técnica de O&M con atribuciones de control de averías en red fija.

---

## 2. Descripción de la Funcionalidad

El módulo de Registro de Itemplan O&M permite dar de alta obras urgentes o programadas de mantenimiento en planta externa (corte de fibra óptica, robo de cables coaxiales, reposición de postes o canalizaciones siniestradas). Para garantizar la gobernanza del proceso:
1. **Control de Acceso por Permiso RBAC:** Solo los usuarios que cuenten con el Permiso 405 activo en su perfil pueden ver y acceder a este módulo.
2. **Restricción de Gerencias Operativas:** A diferencia del registro estándar de despliegue donde intervienen múltiples gerencias de negocio, el formulario de O&M delimita estrictamente la lista de Gerencias a las 3 áreas técnicas responsables de la planta externa fija.

---

## 3. Matriz de Controles de Interfaz de Usuario

| Control / Campo | Tipo | Obligatoriedad | Estado Inicial | Comportamiento Funcional |
| :--- | :--- | :---: | :---: | :--- |
| **Acceso a Menú O&M** | Enlace / Opción Menú | N/A | Condicionado | Visible y habilitado únicamente si el usuario posee el Permiso 405 en su sesión. De lo contrario, no se renderiza. |
| **Alerta Modo Mantenimiento** | Banner informativo | N/A | Oculto | Si el interruptor global de mantenimiento está activo, bloquea la pantalla y muestra la advertencia oficial. |
| **Gerencia O&M** | Selector desplegable | **Sí** | Pendiente selección | Lista **únicamente** las 3 gerencias autorizadas: <br>1. *Gerencia de Operaciones y Mantenimiento Planta Externa (PEX)*<br>2. *Gerencia de Territorio STC Lima*<br>3. *Gerencia de Planta Externa y Despliegue*. |
| **Proyecto Operativo** | Selector dependiente | **Sí** | Deshabilitado | Se activa tras seleccionar la Gerencia, mostrando exclusivamente los proyectos de O&M asociados a ella. |

---

## 4. Diagrama de Flujo Funcional

```mermaid
flowchart TD
    Start(["🟢 Usuario intenta ingresar a Registro O&M"]) --> CheckKillSwitch{"¿Modo Mantenimiento activo? (RN-FIJ-034)"}
    CheckKillSwitch -- "Sí" --> ShowMaintenanceMsg["Bloquea pantalla y muestra advertencia MSG-FIJ-034"]
    ShowMaintenanceMsg --> EndBlocked(["🔴 Operación cancelada"])
    
    CheckKillSwitch -- "No" --> CheckPermiso{"¿Usuario cuenta con Permiso 405? (RN-FIJ-039)"}
    CheckPermiso -- "No" --> DenyAccess["Deniega acceso y muestra MSG-FIJ-039"]
    DenyAccess --> RedirectHome["Redirige a consola principal"]
    RedirectHome --> EndBlocked
    
    CheckPermiso -- "Sí" --> LoadForm["Renderiza formulario de Registro O&M"]
    LoadForm --> FilterGerencias["Carga selector con solo las 3 Gerencias O&M (PEX, STC Lima, Planta Externa)"]
    FilterGerencias --> UserSelectGerencia["Gestor selecciona una de las 3 gerencias autorizadas"]
    UserSelectGerencia --> LoadProjects["Carga proyectos asociados a la gerencia elegida"]
    LoadProjects --> EndSuccess(["🔴 Listo para selección de territorio y contratista"])
```

---

## 5. Reglas de Negocio Aplicables

- **`RN-GLO-002` - Control de Autenticación y Autorización RBAC:** La sesión de usuario debe encontrarse autenticada y activa para interactuar con los módulos de HubLean.
- **`RN-FIJ-034` - Modo Mantenimiento de Registro de Obra:** Cuando la plataforma activa el interruptor de bloqueo por corte técnico o migración, se suspende la creación de nuevas obras.
- **`RN-FIJ-039` - Restricción Exclusiva de Gerencias Institucionales O&M y Permiso 405:** El acceso al registro O&M exige contar con el Permiso 405 en el árbol de seguridad. El formulario restringe obligatoriamente el selector de Gerencias a PEX, STC Lima y Planta Externa/Despliegue, excluyendo gerencias comerciales o no operativas.

---

## 6. Mensajes del Sistema

- **`MSG-FIJ-039`:** "Acceso denegado: El usuario no cuenta con el Permiso 405 de Gestión O&M para registrar obras de mantenimiento."
- **`MSG-FIJ-039A`:** "Filtro de Gerencia aplicado: Se presentan únicamente proyectos asignados a las Gerencias PEX, STC Lima o Planta Externa."
- **`MSG-FIJ-034`:** "El módulo de registro de obras se encuentra temporalmente deshabilitado por mantenimiento programado."

---

## 7. Escenarios de Aceptación (BDD)

```gherkin
@HU-FIJ-016
Característica: Acceso RBAC Permiso 405 y Filtro Restringido de Gerencias O&M

  Escenario: Acceso permitido al formulario de registro O&M
    Dado que el usuario autenticado tiene asignado el Permiso 405
    Y el modo mantenimiento general se encuentra inactivo
    Cuando el usuario ingresa a la opción "Registro de Itemplan O&M"
    Entonces el sistema permite el acceso al formulario
    Y el selector de Gerencias contiene exactamente 3 opciones de mantenimiento

  Escenario: Denegación de acceso a usuario sin Permiso 405
    Dado que el usuario autenticado no posee el Permiso 405
    Cuando intenta acceder a la ruta de Registro de Itemplan O&M
    Entonces el sistema bloquea el ingreso mostrando el mensaje MSG-FIJ-039
    Y redirige al usuario a la página de inicio

  Escenario: Carga de proyectos dependientes tras selección de gerencia O&M
    Dado que el gestor visualiza el formulario O&M
    Cuando selecciona "Gerencia de Operaciones y Mantenimiento Planta Externa (PEX)"
    Entonces el selector de Proyectos se habilita
    Y lista únicamente los proyectos asignados a dicha gerencia
```
