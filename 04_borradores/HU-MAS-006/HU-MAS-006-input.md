---
id: HU-MAS-006
title: "Gobernanza de Firmas Digitales Móvil: Habilitación o Exención de Firma EECC, Asignación TDP y Matriz de Jefes de Contrata"
epic: Más Despliegue (Plan Obra 2.1)
domain: mas_despliegue
bounded_context: mantenimiento_subproyectos_movil
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-MAS-002
  - HU-MAS-004
applicable_business_rules:
  - RN-GLO-001
  - RN-GLO-002
  - RN-MAS-007
  - RN-MAS-015
status: Validado_Funcional
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio:** `mas_despliegue` (Más Despliegue / Subproyectos Móvil)  
> **Fecha de Traspaso:** 2026-09-15  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información que el analista funcional especificó en su requerimiento.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Información omitida, catálogos pendientes o definiciones abiertas.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-MAS-006` ✅ [Dato Entregado]
- **Título de la Historia:** Gobernanza de Firmas Digitales Móvil: Habilitación o Exención de Firma EECC, Asignación TDP y Matriz de Jefes de Contrata ✅ [Dato Entregado]
- **Sistema Origen (Legacy):** HubLean Legacy - Módulo Mantenimiento Subproyecto / Modal Edición ✅ [Dato Entregado]
- **Módulo Funcional:** Mantenimiento de Subproyectos / Modal Configuración / Tab 2 "Firmas del Sub-Proyecto" ✅ [Dato Entregado]
- **Rol de Usuario (Como):** Usuario con Perfil Administrativo (`ROLE_ADMIN_DESPLIEGUE` / `idRol = 1`) ✅ [Dato Entregado]
- **Acción / Necesidad (Quiero):** Configurar el esquema de firmas digitales para las actas de certificación del subproyecto móvil, seleccionando la jefatura/supervisión interna de TDP, administrando el padrón de jefes de contrata por EECC y habilitando o eximiendo la firma de EECC según la necesidad del subproyecto. ✅ [Dato Entregado]
- **Valor / Beneficio (Para):** Establecer con precisión la cadena de custodia y responsabilidad legal en el visado de actas de certificación técnica de obras móviles, diferenciando formalmente la exigencia de firma de contratista frente a obras sin contrata asignada. ✅ [Dato Entregado]

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  La certificación de obras en Más Despliegue culmina con la firma digital secuencial del acta de certificación. En el flujo estándar, firman tanto la EECC (Jefe de Contrata) como los niveles internos de Telefónica del Perú (Supervisor, Jefe TDP, Gerente). Sin embargo, en subproyectos de "Necesidad Imperiosa" o tramitados de manera interna urgente, se requiere eximir la firma de la EECC para que el flujo inicie directamente en el Supervisor TDP.
  *Distinción operativa clave:* Esta configuración define si la contrata firma el acta, lo cual es distinto de la opción `Sin Contrata` (la cual aplica para casos donde no se asocia una contrata a un Itemplan).
- **Paso previo en la operación (✅ Entregado):**  
  El usuario configura los datos técnicos (`HU-MAS-004`) y opciones operativas (`HU-MAS-005`) y hace clic en la pestaña Tab 2 "Firmas del Sub-Proyecto".
- **Paso posterior en la operación (✅ Entregado):**  
  Al certificarse una obra de este subproyecto en el módulo de Certificación (`HU-MAS-001` / Flujo Obras Despliegue), el sistema consulta esta configuración para armar la cadena secuencial de firmantes y despachar las notificaciones correspondientes.
- **Premisa de Estado Operativo (✅ Entregado):**  
  - `PERMITE FIRMA DE JEFE EECC`: Checkbox booleano.
    - Si está **marcado / activo**: Exige obligatoriamente la firma del Jefe de la Empresa Colaboradora como paso previo indispensable en el Acta.
    - Si está **desmarcado / inactivo**: Exime la firma de la contrata (por necesidad imperiosa); la certificación es visada exclusivamente por el personal interno de TDP (`RN-MAS-015`).
  - `FIRMA DIGITAL TDP (INTERNA)`: Selectores individuales select2 con búsqueda sobre usuarios activos con roles específicos (`SUPERVISOR`, `JEFE TDP`, `GERENTE`).
  - `FIRMANTES POR EMPRESA COLABORADORA`: Matriz interactiva con los usuarios que ostentan el rol de Jefe de Empresa Colaboradora (`idRol = 3`), permitiendo asignar los autorizados para visar actas según la contrata ejecutora.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Controles del Tab 2: "Firmas del Sub-Proyecto"
| Campo / Sección | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **PERMITE FIRMA DE JEFE EECC** | Checkbox / Switch | **Sí** | Si está marcado, exige firma del Jefe EECC. Si está desmarcado, exime la firma EECC e inicia en Supervisor TDP. | ✅ [Dato Entregado] |
| **GERENTE TDP** | Selector Select2 (Búsqueda) | **Sí** | Despliega usuarios activos con rol Gerente TDP (`ROLE_GERENTE_TDP` / `idRol = 2`). | ✅ [Dato Entregado] |
| **JEFE TDP** | Selector Select2 (Búsqueda) | **Sí** | Despliega usuarios activos con rol Jefe TDP (`ROLE_JEFE_TDP` / `idRol = 4`). | ✅ [Dato Entregado] |
| **SUPERVISOR TDP** | Selector Select2 (Búsqueda) | **Sí** | Despliega usuarios activos con rol Supervisor Integratel TDP (`ROLE_SUPERVISOR_TDP` / `idRol = 5`). | ✅ [Dato Entregado] |

### 3.2 Matriz: "Firmantes por Empresa Colaboradora (EECC)"
| Columna en Matriz | Tipo de Componente | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Empresa Colaboradora (EECC)** | Texto / Badge | **Sí** | Razón social de la contrata homologada asignada a Más Despliegue. | ✅ [Dato Entregado] |
| **Jefe EECC Asignado** | Selector Múltiple / Dropdown | **Sí** (si firma EECC activa) | Padrón de usuarios activos con rol Jefe EECC (`idRol = 3`) vinculados a dicha contrata. | ✅ [Dato Entregado] |
| **Estado Firmante** | Badge | **Sí** | Indicador de estado del firmante (`ACTIVO` / `INACTIVO`). | ✅ [Dato Entregado] |

> 🚫 **Fuera de Alcance para esta HU:** La ejecución criptográfica de la firma electrónica y la validación de certificados digitales (se maneja en el microservicio transversal de firmas).

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Auditoría de Firmantes** | Toda asignación o remoción de firmantes se registra en el log de auditoría. | ✅ [Validado] |
| **`RN-GLO-002`** | **Permisos de Asignación** | Solo perfiles administrativos pueden alterar la matriz de firmantes de un subproyecto. | ✅ [Validado] |
| **`RN-MAS-007`** | **Secuencia Jerárquica de Firmas** | La firma digital de actas sigue el orden estricto de prelación configurado en el subproyecto. | ✅ [Validado] |
| **`RN-MAS-015`** | **Firma de EECC (Habilitación / Exención)** | Si la opción está desmarcada, el flujo de certificación omite el nivel EECC y arranca en Supervisor TDP. | ✅ [Validado] |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensajes Informativos y de Configuración:**
  - `MSG-MAS-015`: *"Subproyecto configurado con exención de firma de EECC por necesidad imperiosa; la certificación iniciará en Nivel Supervisor TDP."*
  - `MSG-MAS-INF-004`: *"Firmantes internos de Telefónica del Perú asignados correctamente."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-MAS-007`: *"No se puede firmar el acta; se requiere la firma previa del firmante de nivel anterior en la secuencia jerárquica."*
  - `MSG-MAS-ERR-009`: *"Debe asignar obligatoriamente al menos un Gerente, un Jefe TDP y un Supervisor para el subproyecto."*
  - `MSG-MAS-ERR-010`: *"Si la firma de Jefe EECC está activa, debe seleccionar al menos un Jefe de Contrata para cada empresa colaboradora participante."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario Tab 2 Firmas del Subproyecto As-Is
* **Archivo local:** [`assets/modal_subproyecto_tab2_firmas.png`](assets/modal_subproyecto_tab2_firmas.png)
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):**  
  Pestaña Tab 2 con el checkbox "Permite Firma de Jefe EECC", selectores de Gerente, Jefe TDP, Supervisor y la grilla de asignación de firmantes por Empresa Colaboradora.
* **Comportamiento esperado en el nuevo sistema:** Componente de selección reactivo con integración al catálogo transversal de identidades y roles de usuario (`HU-USR-001`).

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_mas_despliegue @mantenimiento_subproyectos_movil
Característica: Gobernanza de Firmas Digitales Móvil y Padrón de Jefes de Contrata

  @happy_path
  Escenario: Bypass de firma de contratista por necesidad imperiosa
    Dado que el usuario desmarca la opción "Permite firma de jefe EECC"
    Y asigna los usuarios de Gerente, Jefe TDP y Supervisor
    Cuando se genera un acta de certificación de este subproyecto
    Entonces el circuito omite el escalón de la contrata e inicia directamente en Supervisión TDP

  @validation @negative
  Escenario: Bloqueo por omisión de firmantes internos obligatorios
    Dado que el usuario intenta guardar la configuración de firmas
    Cuando omite asignar el Gerente, Jefe TDP o Supervisor
    Entonces el sistema bloquea el guardado emitiendo el mensaje MSG-MAS-ERR-009
```

---

## 8. Referencias Documentales y Trazabilidad

- **URL Sistema Actual:** `https://hublean.telefonica.com.pe/mantenimiento/subproyecto#firmas`
- **Jira / Ticket Origen:** `MAS-REQ-006`
- **Módulo Origen:** Módulo de Mantenimiento Subproyectos (Más Despliegue)
