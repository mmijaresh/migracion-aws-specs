---
id: HU-FIJ-064
title: "Formulario y Alta Formal de Itemplan Madre para Crecimiento Vertical Integral"
epic: "HL-133 / Red Fija - Despliegue Fija"
domain: fija
bounded_context: crecimiento_vertical
parent_flow: FL-FIJ-RT-REGIPMCVINTEGRAL
shared_dependencies:
  - usuarios
prerequisites:
  - HU-USR-001
  - HU-FIJ-001
applicable_business_rules:
  - RN-FIJ-001
  - RN-FIJ-008
  - RN-FIJ-050
  - RN-GLO-001
  - RN-GLO-002
status: Draft
priority: Critical
---

# [INPUT BRIEF AVANZADO] Ficha de Levantamiento para Migración de Sistemas

> **Estado del Documento:** Borrador Funcional Traspasado y Auditado  
> **Dominio Piloto:** `fija` (Red Fija / Crecimiento Vertical)  
> **Fecha de Traspaso:** 2026-09-28  
> **Flujo Padre Vinculado:** `FL-FIJ-RT-REGIPMCVINTEGRAL` (`crecimiento_vertical-registro_itemplan_madre_cv_integral.md`)  
> **Leyenda de Auditoría:**  
> - ✅ **[Dato Entregado]:** Información especificada en el flujo oficial y respaldada por código legacy.  
> - ⚠️ **[FALTA AGREGAR / POR DEFINIR]:** Parámetros operacionales o condiciones sujetas a confirmación del analista.

---

## 1. Identificación del Requerimiento

- **Código / ID de Historia:** `HU-FIJ-064`  
- **Título de la Historia:** Formulario y Alta Formal de Itemplan Madre para Crecimiento Vertical Integral  
- **Sistema Origen (Legacy):** Plan Obra 2.0 (CodeIgniter / AS-IS)  
- **Módulo Funcional:** Crecimiento Vertical / Registro Itemplan Madre CV Integral  
- **Rol de Usuario (Como):** Gestor Proyectos CV / Planificador Red  
- **Acción / Necesidad (Quiero):** Gestionar la función de creación de registro macro itemplan, vinculación de clusters y agrupación de edificios en la ruta `/regIPMCVIntegral`.  
- **Valor / Beneficio (Para):** Garantizar la continuidad operacional del despliegue de fibra óptica en edificios y la correcta gestión de catastro vertical.

---

## 2. Contexto Operativo y Flujo del Proceso

- **Contexto actual del negocio (✅ Entregado):**  
  Permite operar la función de `Formulario y Alta Formal de Itemplan Madre para Crecimiento Vertical Integral` vinculada a la ruta `/regIPMCVIntegral` con permiso RBAC `ID: 347`.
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
| **Botón Procesar/Guardar** | Botón Primario | **Sí** | Invoca el controlador backend en `cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php`, validando permiso `347`. | ✅ Dato entregado. |

---

## 4. Reglas de Negocio y Validaciones Aplicables

| Código | Nombre de la Regla | Condición Funcional | ⚠️ Qué falta precisar por el Funcional |
| :--- | :--- | :--- | :--- |
| **`RN-GLO-001`** | **Autenticación y Sesión JWT** | Requiere token activo y validez de sesión de usuario. | ✅ Validado. |
| **`RN-GLO-002`** | **Permisos RBAC por Permiso DB** | Acceso restringido al permiso DB `347` en `constants.php`. | ✅ Validado. |
| **`RN-FIJ-001`** | **Estructura Itemplan Fija** | Código de obra debe cumplir formato estándar de 13 dígitos. | ✅ Validado. |

---

## 5. Mensajería Esperada (Catálogo Oficial)

- **Mensaje de Éxito:** `MSG-SUC-001`  
  *Texto oficial:* *"La operación se ha procesado correctamente para el edificio / obra {itemplan}."*
- **Mensaje de Confirmación (Modal):** `MSG-CNF-001`  
  *Texto oficial:* *"¿Está seguro de guardar los cambios para esta obra de Crecimiento Vertical?"*

---

## Apéndice Técnico: Detalle Empírico del Sistema Legacy (AS-IS)

> **Propósito de Conservación:** Preservar la lógica transaccional extraída del controlador `cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php`, vista `vf_crecimiento_vertical/v_reg_itemplan_madre_cv_integral.php` y modelo `mf_crecimiento_vertical/m_reg_itemplan_madre_cv_integral.php`.

- **Ruta Backend:** `/regIPMCVIntegral`  
- **Controlador Legacy:** `cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php`  
- **Vista Frontend:** `vf_crecimiento_vertical/v_reg_itemplan_madre_cv_integral.php`  
- **Modelo SQL:** `mf_crecimiento_vertical/m_reg_itemplan_madre_cv_integral.php`  
- **ID Permiso DB:** `347`  

```gherkin
@STORY-HU-FIJ-064 @DOMAIN-fija
Característica: Formulario y Alta Formal de Itemplan Madre para Crecimiento Vertical Integral
  Como Gestor Proyectos CV / Planificador Red
  Quiero acceder a la ruta /regIPMCVIntegral
  Para ejecutar Creación de Registro Macro Itemplan, Vinculación de Clusters y Agrupación de Edificios

  @Escenario-01-Exitoso
  Escenario: Operación exitosa en /regIPMCVIntegral con permiso DB 347
    Dado que el usuario tiene sesión activa con permiso DB 347
    Cuando navega a la ruta "/regIPMCVIntegral"
    Y completa la información requerida
    Entonces el sistema procesa la transacción en "cf_crecimiento_vertical/C_reg_itemplan_madre_cv_integral.php"
    Y retorna respuesta exitosa con mensaje "MSG-SUC-001"
```
