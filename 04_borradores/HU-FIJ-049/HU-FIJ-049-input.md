---
id: HU-FIJ-049
title: "Bandeja de Gestión y Validación de Diseños de Crecimiento Vertical"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: crecimiento_vertical
parent_flow: FL-FIJ-RT-GETBANDEJADISENOCV
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-010
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: High
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Crecimiento Vertical)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-GETBANDEJADISENOCV` (`crecimiento_vertical-bandeja_cv_diseno.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-049`  
- **Título de la Historia:** Bandeja de Gestión y Validación de Diseños de Crecimiento Vertical  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Crecimiento Vertical / Bandeja CV Diseño  
- **Rol de Usuario (Como):** Diseñador FO / Validador Técnico EECC  
- **Acción / Necesidad (Quiero):** Gestionar la función de bandeja de revisión, aprobación de planos de fibra en edificios y validación de preciarios en la ruta `/getBandejaDisenoCv`.  
- **Valor / Beneficio (Para):** Garantizar la continuidad operacional del despliegue de fibra óptica en edificios y la correcta gestión de catastro vertical.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Bandeja de Gestión y Validación de Diseños de Crecimiento Vertical` vinculada a la ruta `/getBandejaDisenoCv` con permiso RBAC `ID: 183`.
- **Paso previo en la operación (✅ Entregado):**  
  El usuario ingresa desde la bandeja principal de Crecimiento Vertical o consulta de obras.
- **Paso posterior en la operación (✅ Entregado):**  
  Al guardar o procesar, se actualiza el estado de la obra/edificio en la base de datos y se notifica al orquestador backend.

---

## 3. Comportamiento de Pantalla y Matriz de Campos

| Campo en Pantalla | Tipo de Control | ¿Obligatorio? | Comportamiento en el Borrador | ⚠️ Estado / Qué falta definir |
| :--- | :--- | :---: | :--- | :--- |
| **Buscador Edificio / Itemplan** | Input Text | **Sí** | Permite filtrar por código único de edificio o Itemplan. | ✅ Dato entregado. |
| **Filtro Zonal / EECC** | Select Dropdown | No | Muestra divisiones territoriales y contratistas autorizados. | ✅ Dato entregado. |
| **Tabla DataTable** | Grilla de Resultados | **Sí** | Muestra registros ordenados con paginación, sorting y acciones. | ✅ Dato entregado. |
| **Formulario / Archivo Sustento** | Uploader / Form | **Sí** | Captura datos de expediente o carga masiva de coordenadas/sustentos. | ✅ Dato entregado. |
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Invoca el controlador backend en `cf_crecimiento_vertical/C_bandeja_diseno_cv.php`, validando permiso `183`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `183` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación se ha procesado correctamente para el edificio / obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de guardar los cambios para esta obra de Crecimiento Vertical?"*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_crecimiento_vertical/C_bandeja_diseno_cv.php`, vista `vf_crecimiento_vertical/v_bandeja_diseno_cv.php` y modelo `mf_fija/m_modelo.php`.

- **Ruta Backend:** `/getBandejaDisenoCv`  
- **Controlador Legacy:** `cf_crecimiento_vertical/C_bandeja_diseno_cv.php`  
- **Vista Frontend:** `vf_crecimiento_vertical/v_bandeja_diseno_cv.php`  
- **Modelo SQL:** `mf_fija/m_modelo.php`  
- **ID Permiso DB:** `183`  

```gherkin
@STORY-HU-FIJ-049 @DOMAIN-fija
Característica: Bandeja de Gestión y Validación de Diseños de Crecimiento Vertical
  Como Diseñador FO / Validador Técnico EECC
  Quiero acceder a la ruta /getBandejaDisenoCv
  Para ejecutar Bandeja de Revisión, Aprobación de Planos de Fibra en Edificios y Validación de Preciarios

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /getBandejaDisenoCv con permiso DB 183
    Dado que el usuario tiene sesión activa con permiso DB 183
    Cuando navega a la ruta "/getBandejaDisenoCv"
    Y completa la información requerida
    Entonces el sistema procesa la transacción en "cf_crecimiento_vertical/C_bandeja_diseno_cv.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
