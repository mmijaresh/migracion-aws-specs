---
id: HU-FIJ-010
title: Gobernanza, Edición Inline y Padrón de Firmantes EECC con Segmentación por Ámbitos
epic: Fija / Mantenimiento de Proyectos
domain: fija
parent_flow: "FL-FIJ-RT-ACTIVIDADES_Y_FIRMANTES_EECC"
bounded_context: padron_firmantes_eecc
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-006
applicable_business_rules:
  - RN-GLO-002
  - RN-GLO-005
  - RN-FIJ-020
  - RN-FIJ-024
  - RN-FIJ-033
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `fija` (Red Fija / Plan Obra 2.0)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información de integración SSO complementaria.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-010` ✅ **[Dato Entregado]**
- **Título de la Historia:** Gobernanza, Edición Inline y Padrón de Firmantes EECC con Segmentación por Ámbitos (Despliegue, Operaciones, Calidad Red) ✅ **[Dato Entregado]**
- **Sistema Origen (Legacy):** Plan de Obras / HubLean Fija ✅ **[Dato Entregado]**
- **Módulo Funcional:** Mantenimiento de Proyectos / Tab "FIRMA EECC" ✅ **[Dato Entregado]**
- **Rol de Usuario (Como):** Administrador de Seguridad / Gestor Integratel de Red Fija ✅ **[Dato Entregado]**
- **Acción / Necesidad (Quiero):** Gestionar el padrón oficial de usuarios firmantes de empresas colaboradoras (EECC) mediante una tabla con capacidad de edición directa en fila (inline), asignando tipo de planta (Externa/Interna), estado operativo y ámbitos específicos de firma (Despliegue, Operaciones, Calidad Red) ✅ **[Dato Entregado]**
- **Valor / Beneficio (Para):** Autorizar y gobernar con precisión qué personas de las contratas tienen facultad legal para suscribir digitalmente las Actas de Certificación según la tipología operativa de la obra ✅ **[Dato Entregado]**

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Las actas de certificación de obras de red fija requieren la firma electrónica de los responsables de las empresas colaboradoras. Para evitar firmas indebidas, el sistema mantiene un padrón centralizado donde se segmenta a qué ámbito de negocio pertenece cada firmante (obras de despliegue, mantenimiento operativo o calidad de red).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario administrador ingresa a `Mantenimiento de Proyectos` y selecciona la pestaña `FIRMA EECC`.
- **Paso posterior en la operación (✅ Entregado):**  
  Al momento de certificar una obra (`HU-FIJ-006` y `RN-FIJ-020`), el motor de firmas verifica contra este padrón si el usuario de la contrata cuenta con permiso activo para el tipo de planta y ámbito del proyecto.
- **Premisa de Estado Operativo (✅ Entregado):**  
  Solo los firmantes en estado `ACTIVO` y con al menos un ámbito seleccionado pueden suscribir actas.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles Superiores de Cabecera
- **Buscador Reactivo:** Campo de texto para filtrar rápidamente por nombre, usuario o razón social de contrata ✅ **[Dato Entregado]**.
- **Botón Primario "NUEVO":** Permite incorporar un nuevo usuario firmante al padrón institucional ✅ **[Dato Entregado]**.

### 3.2 Grilla con Edición Inline
La grilla no requiere abrir un modal para modificar registros existentes. Al hacer clic en el botón de acción (icono lápiz), se desbloquean los controles editables directamente sobre la fila correspondiente:

| Columna en Grilla | Tipo de Control (Modo Lectura) | Tipo de Control (Modo Edición Inline) | ¿Obligatorio? | Opciones y Comportamiento |
| :--- | :--- | :--- | :---: | :--- |
| **`#`** | Texto / Numérico | Solo lectura | No | Identificador correlativo / Ordinal de fila. |
| **`RESPONSABLE`** | Texto | Solo lectura | No | Nombre y apellidos completos del firmante. |
| **`USUARIO`** | Texto / Badge | Solo lectura | No | Identificador de cuenta de usuario / login. |
| **`EECC`** | Texto | Selector Dropdown | **Sí** | Razón social de la contratista: `COBRA`, `COMFICA`, `DOMINION`, `ERICSSON`, `HF TELECOM`, `HUAWEI`, `INDRA`, `LARI`, `LITEYCA`. |
| **`TIPO PLANTA`** | Badge | Selector Dropdown | **Sí** | Opciones: `PLANTA EXTERNA`, `PLANTA INTERNA`. |
| **`DESPLIEGUE`** | Icono Check / Guion | Checkbox interactivo | No | Marcado (`true`): Habilita firma en obras de repliegue, infraestructura y modernización. |
| **`OPERACIONES`** | Icono Check / Guion | Checkbox interactivo | No | Marcado (`true`): Habilita firma en circuito de mantenimiento y operación de planta. |
| **`CALIDAD RED`** | Icono Check / Guion | Checkbox interactivo | No | Marcado (`true`): Habilita firma en proyectos de aseguramiento y monitoreo de red. |
| **`ESTADO`** | Badge (Verde/Gris) | Selector Dropdown | **Sí** | Opciones: `ACTIVO`, `INACTIVO`. |
| **`ACCION`** | Botón Lápiz (Editar) | Botones "Guardar" (Check) / "Cancelar" (Cruz) | **Sí** | Alterna entre visualización estática y controles activos inline. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | Estado |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Prerrequisito de Autenticación y Rol Activo (RBAC / JWT)** | Solo administradores de seguridad o gestores de red fija pueden modificar el padrón de firmantes EECC. | ✅ Validado |
| **`RN-GLO-005`** | **Circuito Universal Jerárquico de Firmas Digitales** | Rige el estándar transversal de 4 niveles secuenciales para la suscripción formal de actas. | ✅ Validado |
| **`RN-FIJ-020`** | **Circuito Universal Jerárquico de Firmas Digitales (Fija)** | La firma de la contrata constituye el Nivel 1 del circuito de certificación cuando está habilitada. | ✅ Validado |
| **`RN-FIJ-024`** | **Condicionamiento y Exclusión Dinámica de Firma Jefe EECC** | Si el subproyecto exige firma EECC, el firmante debe pertenecer a la contrata adjudicataria de la obra. | ✅ Validado |
| **`RN-FIJ-033`** | **Gobernanza de Firmantes EECC con Segmentación por Ámbitos** | Un firmante activo debe tener asignado Tipo de Planta y al menos un ámbito operativo habilitado (Despliegue, Operaciones o Calidad Red). Al guardar inline, el sistema valida la coherencia y actualiza permisos de forma inmediata. | ✅ Validado |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-FIJ-033`  
  *Texto oficial:* `"Permisos y ámbitos del firmante EECC {usuario} actualizados correctamente."`
- **Mensaje de Error de Validación:**  
  *Texto:* `"Debe seleccionar al menos un ámbito operativo (Despliegue, Operaciones o Calidad Red) para mantener al firmante en estado ACTIVO."`

---

## 6. Evidencias Visuales y Referencias

- **Pestaña UI Origen:** Mantenimiento de Proyectos -> Tab `FIRMA EECC`.
- **Mecanismo UX:** Edición rápida en grilla (inline editing) sin modales emergentes para agilizar la actualización de permisos de contratas.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_fija @padron_firmantes_eecc
Característica: Gobernanza y Edición Inline del Padrón de Firmantes EECC

  @happy_path
  Escenario: Actualización inline exitosa de ámbitos de firma para responsable de contrata
    Dado que el administrador ubica a un firmante de la contrata "COBRA" en la grilla
    Cuando presiona el botón de acción editar en la fila correspondiente
    Entonces se habilitan inline los controles de Tipo de Planta, Despliegue, Operaciones y Calidad Red
    Cuando marca los ámbitos "Despliegue" y "Operaciones" y pulsa guardar
    Entonces el sistema persiste los permisos de firma en tiempo real
    Y notifica la actualización con el mensaje MSG-FIJ-033

  @validation @negative
  Escenario: Bloqueo de estado activo sin ningún ámbito operativo asignado
    Dado que el usuario edita inline un firmante en estado "ACTIVO"
    Cuando desmarca simultáneamente las casillas de Despliegue, Operaciones y Calidad Red
    Y presiona el botón de guardar fila
    Entonces el sistema bloquea la persistencia
    Y exige seleccionar al menos un ámbito operativo para mantener al firmante en estado ACTIVO
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 159 (`HU-FIJ-010`)
- **Jira / Requerimiento:** `REQ-FIJ-010 / HU-FIJ-010`
- **Flujo de Negocio Asociado:** `02_contexto/flujos/fija/mantenimiento_actividades_y_firmantes_eecc.md`
