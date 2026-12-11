---
id: HU-USR-003
title: Formulario Base de Identidad (Perú), Datos de Contacto Verificados, Unicidad de EECC y Repositorio de Firma Gráfica
epic: Mantenimiento de Maestros
domain: usuarios
bounded_context: administracion_usuarios
shared_dependencies:
  - seguridad
  - firmas_digitales
prerequisites:
  - HU-USR-001
applicable_business_rules:
  - RN-GLO-002
  - RN-USR-001
  - RN-USR-004
  - RN-USR-005
  - RN-USR-006
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `usuarios` (Administración de Datos Generales e Identidad)  
> **Fecha de Traspaso:** 2026-09-10  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información funcional confirmada en base a la normativa de identidad de Perú y especificaciones de contratas.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Integración con el servicio web de consulta RENIEC (opcional/fase 2).

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-USR-003`
- **Título de la Historia:** Formulario Base de Identidad (Perú), Datos de Contacto Verificados, Unicidad de EECC y Repositorio de Firma Gráfica
- **Sistema Origen (Legacy):** HubLean / Mantenimiento de Usuarios (`HL-134`)
- **Módulo Funcional:** Registro y Gestión de Usuarios / Datos Generales
- **Rol de Usuario (Como):** Administrador de Seguridad / Gestor Integratel
- **Acción / Necesidad (Quiero):** Registrar y modificar los datos de filiación e identidad de usuarios conforme a la normativa peruana, validar su correo electrónico, vincularlos a su única Empresa Colaboradora y cargar su imagen de firma gráfica digital.
- **Valor / Beneficio (Para):** Garantizar la integridad civil de las identidades, mantener la relación contractual unívoca con las contratas y habilitar el estampado fidedigno de rúbricas en las actas oficiales de obra.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Todo trabajador que opera en HubLean debe contar con una ficha de identidad validada. Dado que muchos emiten aprobaciones de obra, la firma manuscrita digitalizada es un artefacto crítico para la validez legal de las actas de certificación.
- **Paso previo en la operación (✅ Entregado):**  
  El Administrador pulsa *"Nuevo Usuario"* o *"Editar"* en la bandeja principal (`HU-USR-001`).
- **Paso posterior en la operación (✅ Entregado):**  
  Una vez completada la pestaña de datos generales, el gestor avanza hacia la parametrización de perfiles Fija (`HU-USR-004`) o Más Despliegue (`HU-USR-005`).
- **Premisa de Estado Operativo:**  
  No se permite guardar un usuario sin documento de identidad válido ni sin asignar la EECC empleadora.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

### 3.1 Pestaña "Datos Generales del Usuario"

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento y Validaciones | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **TIPO DE DOCUMENTO** | Select dropdown | **Sí** | Opciones: `DNI` (Perú), `CARNET DE EXTRANJERÍA`, `PASAPORTE`. Por defecto: `DNI`. Al cambiar de tipo, actualiza la máscara y regex del número. | ✅ Dato entregado. |
| **NÚMERO DE DOCUMENTO** | Input texto | **Sí** | Validación estricta: `DNI` (8 dígitos exactos), `CARNET DE EXTRANJERÍA` (9-12 alfanuméricos), `PASAPORTE` (6-12 alfanuméricos). Verifica unicidad contra BD. | ✅ Dato entregado. |
| **NOMBRES** | Input texto | **Sí** | Soporta nombres simples o compuestos (alfabético, tildes, diéresis, espacios; máx 100 caracteres). | ✅ Dato entregado. |
| **APELLIDO PATERNO** | Input texto | **Sí** | Primer apellido obligatorio (alfabético; máx 50 caracteres). | ✅ Dato entregado. |
| **APELLIDO MATERNO** | Input texto | **Sí** | Segundo apellido obligatorio (alfabético; máx 50 caracteres). | ✅ Dato entregado. |
| **NÚMERO DE CELULAR** | Input con máscara | No | Formato Perú: 9 dígitos numéricos. Aplica máscara visual en bloques de 3 dígitos (`123 123 123`). Regex: `^9[0-9]{8}$`. | ✅ Dato entregado. |
| **CORREO ELECTRÓNICO** | Input email | **Sí** | Validación sintáctica RFC 5322. Dispara proceso asíncrono de verificación con código OTP de 6 dígitos al registrarse o modificarse. | ✅ Dato entregado. |
| **EMPRESA COLABORADORA (EECC)** | Select dropdown | **Sí** | Selección unitaria estricta (`RN-USR-006`). Despliega catálogo de EECC activas (ej: `TELEFÓNICA DEL PERÚ`, `COBRA PERÚ S.A.`, `COMFICA`, `DOMINION`). | ✅ Dato entregado. |
| **FIRMA DIGITAL GRÁFICA** | Uploader de imagen | No | Permite seleccionar archivo PNG (fondo transparente) o JPG. Tamaño máx: **2 MB**. Previsualiza rúbrica en pantalla y permite eliminar/reemplazar. | ✅ Dato entregado. |
| **Botón GUARDAR DATOS** | Botón Primario | **Sí** | Valida campos requeridos y persiste la información base del usuario. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-002`** | **Autenticación y Rol Activo** | Solo administradores autorizados pueden dar de alta o modificar usuarios. | ✅ Validado. |
| **`RN-USR-001`** | **Documentos de Identidad Nacional** | Reglas de formato exacto para DNI, Carnet de Extranjería y Pasaporte. | ✅ Validado. |
| **`RN-USR-004`** | **Verificación de Correo Electrónico** | Formato RFC 5322 y flujo de código OTP con validez de 15 minutos. | ✅ Validado. |
| **`RN-USR-005`** | **Especificaciones de Firma Gráfica** | Formato PNG/JPG, tamaño máx 2 MB y almacenamiento cloud seguro. | ✅ Validado. |
| **`RN-USR-006`** | **Unicidad de Empresa Colaboradora** | Restricción estricta: un usuario pertenece a una única EECC. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-003`  
  *Texto oficial:* *"Los datos generales del usuario {username} han sido guardados correctamente."*
- **Mensajes de Error y Bloqueo:**
  - `MSG-ERR-005`: *"El número de DNI ingresado no es válido. Debe contener exactamente 8 dígitos numéricos."*
  - `MSG-ERR-006`: *"Ya existe un usuario activo registrado con el documento de identidad {numero_documento}."*
  - `MSG-ERR-007`: *"La imagen de la firma supera el tamaño máximo permitido de 2 MB o no corresponde a un formato PNG/JPG válido."*
  - `MSG-ERR-008`: *"El formato del correo electrónico es inválido."*

---

## 6. Evidencias Visuales (Capturas As-Is / Mockups)

### Referencia Visual 01: Formulario Legacy de Datos de Usuario
* **Archivo local:** `assets/formulario_datos_generales_usuario.png`
* **Tipo de Referencia:** `[Sistema Actual - As-Is]`
* **Descripción Funcional (✅ Entregada):** Formulario modal con selectores de identidad, campos de nombres, contrata unitaria y uploader de firma digital con vista previa.

---

## 7. Criterios de Aceptación Funcionales (Escenarios BDD / Gherkin)

```gherkin
# language: es
@dominio_usuarios @administracion_usuarios
Característica: Alta y Edición de Datos Generales, DNI y Carga de Firma Digital

  @smoke @happy_path
  Escenario: Registro exitoso de datos de usuario y firma manuscrita digital
    Dado que un administrador ingresa los datos personales del nuevo usuario
    Cuando adjunta el archivo PNG de firma manuscrita de 1 MB
    Y guarda el formulario de usuario
    Entonces el sistema valida la unicidad del DNI y persiste los datos emitiendo MSG-SUC-003

  @validation @negative
  Escenario: Rechazo de registro por DNI duplicado o inválido
    Dado que el administrador ingresa un DNI de 7 dígitos o perteneciente a otro usuario activo
    Cuando intenta guardar el registro de usuario
    Entonces el sistema bloquea la transacción emitiendo la alerta MSG-ERR-005 o MSG-ERR-006
```

---

## 8. Referencias Documentales y Trazabilidad

- **Matriz de Operaciones:** Fila 162 (`HL-134` / `HU-USR-003`)
- **Jira / Requerimiento:** `REQ-IAM-003 / HU-USR-003`
